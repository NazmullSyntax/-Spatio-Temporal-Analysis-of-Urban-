from pathlib import Path

import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from sklearn.cluster import KMeans
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import StandardScaler
from torch.utils.data import DataLoader, TensorDataset


SEED = 42
N_FOLDS = 5
K_NEIGHBORS = 4
CONTEXT_STEPS = 3
EPOCHS = 40
BATCH_SIZE = 256
FEATURE_COLUMNS = ["NDVI", "NDBI", "LST_Night", "Population", "Year"]
TARGET_COLUMN = "LST"


class SpatioTemporalNetwork(nn.Module):
    def __init__(self, feature_count):
        super().__init__()
        hidden_size = 64
        node_count = K_NEIGHBORS + 1
        self.input_projection = nn.Sequential(
            nn.Linear(feature_count, hidden_size),
            nn.LayerNorm(hidden_size),
            nn.GELU(),
        )
        self.spatial_position = nn.Parameter(
            torch.zeros(1, 1, node_count, hidden_size)
        )
        self.spatial_attention = nn.MultiheadAttention(
            hidden_size, num_heads=4, batch_first=True
        )
        self.spatial_norm = nn.LayerNorm(hidden_size)
        self.spatial_feed_forward = nn.Sequential(
            nn.Linear(hidden_size, hidden_size * 2),
            nn.GELU(),
            nn.Dropout(0.1),
            nn.Linear(hidden_size * 2, hidden_size),
        )
        self.spatial_feed_forward_norm = nn.LayerNorm(hidden_size)
        self.temporal_position = nn.Parameter(
            torch.zeros(1, CONTEXT_STEPS, hidden_size)
        )
        self.temporal_attention = nn.MultiheadAttention(
            hidden_size, num_heads=4, batch_first=True
        )
        self.temporal_norm = nn.LayerNorm(hidden_size)
        self.temporal_feed_forward = nn.Sequential(
            nn.Linear(hidden_size, hidden_size * 2),
            nn.GELU(),
            nn.Dropout(0.1),
            nn.Linear(hidden_size * 2, hidden_size),
        )
        self.temporal_feed_forward_norm = nn.LayerNorm(hidden_size)
        self.regressor = nn.Sequential(
            nn.Linear(hidden_size, 32),
            nn.GELU(),
            nn.Dropout(0.1),
            nn.Linear(32, 1),
        )
        nn.init.normal_(self.spatial_position, std=0.02)
        nn.init.normal_(self.temporal_position, std=0.02)

    def forward(self, inputs):
        batch_size, time_steps, node_count, _ = inputs.shape
        hidden = self.input_projection(inputs) + self.spatial_position
        hidden = hidden.reshape(batch_size * time_steps, node_count, -1)
        spatial_output, _ = self.spatial_attention(
            hidden, hidden, hidden, need_weights=False
        )
        hidden = self.spatial_norm(hidden + spatial_output)
        hidden = self.spatial_feed_forward_norm(
            hidden + self.spatial_feed_forward(hidden)
        )

        center = hidden[:, 0, :].reshape(batch_size, time_steps, -1)
        center = center + self.temporal_position
        temporal_output, _ = self.temporal_attention(
            center, center, center, need_weights=False
        )
        center = self.temporal_norm(center + temporal_output)
        center = self.temporal_feed_forward_norm(
            center + self.temporal_feed_forward(center)
        )
        return self.regressor(center[:, -1, :]).squeeze(-1)


def build_samples(frame):
    """Build 3-step inputs with each center's four nearest same-split cells."""
    location_table = (
        frame.groupby("grid_id", sort=True)[["lat", "lon"]]
        .first()
        .sort_index()
    )
    if len(location_table) <= K_NEIGHBORS:
        raise ValueError(
            f"A fold partition needs at least {K_NEIGHBORS + 1} grid cells; "
            f"found {len(location_table)}."
        )

    coordinates_radians = np.deg2rad(location_table[["lat", "lon"]].to_numpy())
    neighbor_search = NearestNeighbors(
        n_neighbors=K_NEIGHBORS + 1,
        algorithm="ball_tree",
        metric="haversine",
    ).fit(coordinates_radians)
    _, neighbor_indices = neighbor_search.kneighbors(coordinates_radians)
    cell_ids = location_table.index.to_list()

    neighbors_by_cell = {}
    for row_index, cell_id in enumerate(cell_ids):
        nearest = [
            cell_ids[index]
            for index in neighbor_indices[row_index]
            if cell_ids[index] != cell_id
        ][:K_NEIGHBORS]
        if len(nearest) != K_NEIGHBORS:
            raise RuntimeError(f"Could not find four neighbors for {cell_id}.")
        neighbors_by_cell[cell_id] = nearest

    groups = {
        cell_id: group.sort_values("Year").reset_index(drop=True)
        for cell_id, group in frame.groupby("grid_id", sort=False)
    }
    inputs = []
    targets = []
    sample_cells = []
    sample_years = []

    for cell_id in cell_ids:
        center_history = groups[cell_id]
        node_ids = [cell_id] + neighbors_by_cell[cell_id]
        node_histories = {
            node_id: groups[node_id].set_index("Year", drop=False)
            for node_id in node_ids
        }

        for end_index in range(CONTEXT_STEPS - 1, len(center_history)):
            context = center_history.iloc[
                end_index - CONTEXT_STEPS + 1 : end_index + 1
            ]
            context_years = context["Year"].tolist()
            if any(
                not set(context_years).issubset(node_histories[node_id].index)
                for node_id in node_ids[1:]
            ):
                continue

            node_sequences = [
                node_histories[node_id]
                .loc[context_years, FEATURE_COLUMNS]
                .to_numpy(dtype=np.float32)
                for node_id in node_ids
            ]
            inputs.append(np.stack(node_sequences, axis=1))
            targets.append(float(context.iloc[-1][TARGET_COLUMN]))
            sample_cells.append(cell_id)
            sample_years.append(int(context.iloc[-1]["Year"]))

    if not inputs:
        raise ValueError("No complete temporal samples could be constructed.")
    return (
        np.asarray(inputs, dtype=np.float32),
        np.asarray(targets, dtype=np.float32),
        np.asarray(sample_cells),
        np.asarray(sample_years, dtype=np.int64),
    )


def evaluate_fold(train_frame, validation_frame, fold, device):
    x_train_raw, y_train_raw, _, _ = build_samples(train_frame)
    x_validation_raw, y_validation, _, _ = build_samples(validation_frame)

    feature_scaler = StandardScaler()
    feature_scaler.fit(train_frame[FEATURE_COLUMNS].to_numpy())
    target_scaler = StandardScaler()
    y_train = target_scaler.fit_transform(y_train_raw.reshape(-1, 1)).ravel()

    x_train = feature_scaler.transform(
        x_train_raw.reshape(-1, len(FEATURE_COLUMNS))
    ).reshape(x_train_raw.shape)
    x_validation = feature_scaler.transform(
        x_validation_raw.reshape(-1, len(FEATURE_COLUMNS))
    ).reshape(x_validation_raw.shape)

    train_dataset = TensorDataset(
        torch.from_numpy(np.ascontiguousarray(x_train)),
        torch.from_numpy(np.ascontiguousarray(y_train, dtype=np.float32)),
    )
    train_loader = DataLoader(
        train_dataset, batch_size=BATCH_SIZE, shuffle=True
    )

    torch.manual_seed(SEED + fold)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(SEED + fold)
    model = SpatioTemporalNetwork(len(FEATURE_COLUMNS)).to(device)
    optimizer = torch.optim.AdamW(
        model.parameters(), lr=1e-3, weight_decay=1e-4
    )
    criterion = nn.MSELoss()

    model.train()
    for _ in range(EPOCHS):
        for batch_x, batch_y in train_loader:
            batch_x = batch_x.to(device)
            batch_y = batch_y.to(device)
            optimizer.zero_grad(set_to_none=True)
            loss = criterion(model(batch_x), batch_y)
            loss.backward()
            optimizer.step()

    model.eval()
    with torch.inference_mode():
        prediction_scaled = model(
            torch.from_numpy(np.ascontiguousarray(x_validation)).to(device)
        ).cpu().numpy()
    predictions = target_scaler.inverse_transform(
        prediction_scaled.reshape(-1, 1)
    ).ravel()

    return y_validation, predictions, len(y_train_raw), len(y_validation)


def main():
    project_dir = Path(__file__).resolve().parent
    data_path = (
        project_dir
        / "01_data"
        / "master"
        / "dhaka_green_space_master.csv"
    )
    output_path = (
        project_dir
        / "06_final_output"
        / "verified_sttn_spatial_metrics.csv"
    )

    np.random.seed(SEED)
    torch.manual_seed(SEED)
    torch.set_num_threads(min(torch.get_num_threads(), 4))
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Using device: {device}")

    data = pd.read_csv(data_path)
    required_columns = [
        "grid_id",
        "Year",
        "lat",
        "lon",
        *FEATURE_COLUMNS,
        TARGET_COLUMN,
    ]
    missing_columns = sorted(set(required_columns) - set(data.columns))
    if missing_columns:
        raise ValueError(f"Dataset is missing required columns: {missing_columns}")
    if TARGET_COLUMN in FEATURE_COLUMNS:
        raise RuntimeError("The target column must never be used as an input.")

    complete = data.dropna(subset=required_columns).copy()
    if complete.empty:
        raise ValueError("No complete observations are available for training.")
    if complete.duplicated(["grid_id", "Year"]).any():
        raise ValueError("The dataset contains duplicate grid_id/year rows.")

    locations = (
        complete.groupby("grid_id", sort=True)[["lat", "lon"]]
        .first()
        .sort_index()
    )
    kmeans = KMeans(
        n_clusters=N_FOLDS,
        random_state=SEED,
        n_init=10,
    )
    locations["spatial_fold"] = kmeans.fit_predict(
        locations[["lat", "lon"]].to_numpy()
    )
    fold_by_cell = locations["spatial_fold"].to_dict()
    complete["spatial_fold"] = complete["grid_id"].map(fold_by_cell)

    print(
        f"Complete observations: {len(complete)}; "
        f"unique grid cells: {len(locations)}"
    )
    print(
        "Four-neighbor graphs are constructed separately inside each "
        "training and validation split; LST is never an input."
    )

    fold_results = []
    out_of_fold_targets = []
    out_of_fold_predictions = []
    for fold in range(N_FOLDS):
        train_frame = complete.loc[complete["spatial_fold"] != fold].copy()
        validation_frame = complete.loc[
            complete["spatial_fold"] == fold
        ].copy()
        train_locations = set(train_frame["grid_id"].unique())
        validation_locations = set(validation_frame["grid_id"].unique())
        if train_locations.intersection(validation_locations):
            raise RuntimeError(f"Grid-cell leakage detected in fold {fold}.")

        y_validation, predictions, n_train, n_validation = evaluate_fold(
            train_frame, validation_frame, fold, device
        )
        out_of_fold_targets.extend(y_validation.tolist())
        out_of_fold_predictions.extend(predictions.tolist())
        fold_results.append(
            {
                "Fold": fold + 1,
                "N_Train": n_train,
                "N_Val": n_validation,
                "N_Train_Locations": len(train_locations),
                "N_Val_Locations": len(validation_locations),
                "R2": r2_score(y_validation, predictions),
                "RMSE": np.sqrt(mean_squared_error(y_validation, predictions)),
                "MAE": mean_absolute_error(y_validation, predictions),
            }
        )
        print(
            f"Fold {fold + 1}/{N_FOLDS} | "
            f"R2: {fold_results[-1]['R2']:.4f} | "
            f"RMSE: {fold_results[-1]['RMSE']:.4f} | "
            f"MAE: {fold_results[-1]['MAE']:.4f}"
        )

    overall_targets = np.asarray(out_of_fold_targets)
    overall_predictions = np.asarray(out_of_fold_predictions)
    fold_results.append(
        {
            "Fold": "Overall_OOF",
            "N_Train": "",
            "N_Val": len(overall_targets),
            "N_Train_Locations": "",
            "N_Val_Locations": len(locations),
            "R2": r2_score(overall_targets, overall_predictions),
            "RMSE": np.sqrt(
                mean_squared_error(overall_targets, overall_predictions)
            ),
            "MAE": mean_absolute_error(overall_targets, overall_predictions),
        }
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(fold_results).to_csv(output_path, index=False)
    overall = fold_results[-1]
    print(
        f"Overall out-of-fold | R2: {overall['R2']:.4f} | "
        f"RMSE: {overall['RMSE']:.4f} | MAE: {overall['MAE']:.4f}"
    )
    print(f"Saved metrics: {output_path}")


if __name__ == "__main__":
    main()
