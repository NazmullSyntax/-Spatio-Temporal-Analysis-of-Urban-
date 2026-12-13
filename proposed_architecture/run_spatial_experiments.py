"""Leakage-safe 5-fold spatial experiments for the original and improved STTN."""

import copy
import json
import random
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import GroupKFold
from sklearn.preprocessing import StandardScaler
from torch.utils.data import DataLoader, TensorDataset
from xgboost import XGBRegressor

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from architecture import STTN_Model
from improved_sttn import ImprovedSTTN


DATA_PATH = PROJECT_ROOT / "01_data" / "master" / "dhaka_green_space_master.csv"
RESULTS_DIR = PROJECT_ROOT / "03_results" / "sttn_experiments"
BASE_FEATURES = ["NDVI", "NDBI", "LST_Night", "Population", "Year"]
SEQUENCE_FEATURES = ["NDVI", "NDBI", "LST_Night", "Population", "Year"]


def seed_everything(seed):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def haversine_km(lat1, lon1, lat2, lon2):
    lat1, lon1, lat2, lon2 = map(np.radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = np.sin(dlat / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon / 2) ** 2
    return 6371.0 * 2 * np.arcsin(np.sqrt(np.clip(a, 0, 1)))


def spatial_features(rows, train, radius_km, scale_features):
    aggregated = np.empty((len(rows), len(scale_features)), dtype=np.float32)
    train_by_year = {year: part for year, part in train.groupby("Year")}
    for i, row in rows.reset_index(drop=True).iterrows():
        candidates = train_by_year.get(row["Year"])
        if candidates is None or len(candidates) == 0:
            aggregated[i] = np.nan
            continue
        candidates = candidates[candidates["grid_id"] != row["grid_id"]]
        if len(candidates) == 0:
            aggregated[i] = np.nan
            continue
        distances = haversine_km(
            row["lat"], row["lon"], candidates["lat"].to_numpy(), candidates["lon"].to_numpy()
        )
        neighbors = candidates.iloc[np.flatnonzero(distances <= radius_km)]
        if len(neighbors) == 0:
            nearest = np.argsort(distances)[:8]
            neighbors = candidates.iloc[nearest]
        aggregated[i] = neighbors[scale_features].mean().to_numpy(dtype=np.float32)
    return aggregated


def build_temporal_sequences(rows, full_data, sequence_scaler):
    sequence = np.zeros((len(rows), 6, len(SEQUENCE_FEATURES)), dtype=np.float32)
    mask = np.zeros((len(rows), 6), dtype=bool)
    for i, row in rows.reset_index(drop=True).iterrows():
        history = full_data[
            (full_data["grid_id"] == row["grid_id"]) &
            (full_data["Year"] <= row["Year"])
        ].sort_values("Year")
        values = history[SEQUENCE_FEATURES].to_numpy(dtype=np.float32)
        if len(values):
            values = sequence_scaler.transform(values)
            sequence[i, :len(values)] = values
            mask[i, :len(values)] = True
    return sequence, mask


def metrics(y_true, y_pred):
    return {
        "MAE": float(mean_absolute_error(y_true, y_pred)),
        "RMSE": float(np.sqrt(mean_squared_error(y_true, y_pred))),
        "R2": float(r2_score(y_true, y_pred)),
    }


def train_original(train_x, train_y, seed):
    seed_everything(seed)
    model = STTN_Model(input_shape=train_x.shape[1])
    optimizer = torch.optim.Adam(model.parameters(), lr=0.005, weight_decay=1e-4)
    criterion = nn.MSELoss()
    loader = DataLoader(TensorDataset(
        torch.tensor(train_x, dtype=torch.float32),
        torch.tensor(train_y, dtype=torch.float32).view(-1, 1),
    ), batch_size=32, shuffle=True)
    best_state = copy.deepcopy(model.state_dict())
    best_loss = np.inf
    patience = 10
    wait = 0
    for epoch in range(100):
        model.train()
        epoch_loss = 0.0
        for bx, by in loader:
            optimizer.zero_grad()
            loss = criterion(model(bx), by)
            loss.backward()
            optimizer.step()
            epoch_loss += loss.item() * len(bx)
        epoch_loss /= len(train_x)
        if epoch_loss < best_loss - 1e-6:
            best_loss = epoch_loss
            best_state = copy.deepcopy(model.state_dict())
            wait = 0
        else:
            wait += 1
            if wait >= patience:
                break
    model.load_state_dict(best_state)
    return model


def train_improved(train, train_y, test, seed):
    seed_everything(seed)
    sequence_scaler = StandardScaler()
    train_sequence_data = train[SEQUENCE_FEATURES].to_numpy(dtype=np.float32)
    sequence_scaler.fit(train_sequence_data)

    train_seq, train_mask = build_temporal_sequences(train, train, sequence_scaler)
    test_seq, test_mask = build_temporal_sequences(test, pd.concat([train, test], ignore_index=True), sequence_scaler)

    base_scaler = StandardScaler()
    train_base = base_scaler.fit_transform(train[BASE_FEATURES])
    test_base = base_scaler.transform(test[BASE_FEATURES])

    local_features = spatial_features(train, train, 1.0, ["NDVI", "NDBI", "LST_Night", "Population"])
    test_local = spatial_features(test, train, 1.0, ["NDVI", "NDBI", "LST_Night", "Population"])
    broad_features = spatial_features(train, train, 5.0, ["NDVI", "NDBI", "LST_Night", "Population"])
    test_broad = spatial_features(test, train, 5.0, ["NDVI", "NDBI", "LST_Night", "Population"])

    spatial_scaler = StandardScaler()
    local_features = spatial_scaler.fit_transform(local_features)
    test_local = spatial_scaler.transform(test_local)
    broad_features = spatial_scaler.fit_transform(broad_features)
    test_broad = spatial_scaler.transform(test_broad)

    target_scaler = StandardScaler()
    train_y_scaled = target_scaler.fit_transform(train_y.reshape(-1, 1)).ravel().astype(np.float32)

    model = ImprovedSTTN(temporal_dim=5, spatial_dim=4)
    optimizer = torch.optim.AdamW(model.parameters(), lr=0.003, weight_decay=1e-3)
    criterion = nn.MSELoss()

    tensors = [
        torch.tensor(train_base, dtype=torch.float32),
        torch.tensor(train_seq, dtype=torch.float32),
        torch.tensor(train_mask, dtype=torch.bool),
        torch.tensor(local_features, dtype=torch.float32),
        torch.tensor(broad_features, dtype=torch.float32),
        torch.tensor(train_y_scaled, dtype=torch.float32).view(-1, 1),
    ]
    loader = DataLoader(TensorDataset(*tensors), batch_size=32, shuffle=True)

    best_state = copy.deepcopy(model.state_dict())
    best_loss = np.inf
    wait = 0
    for epoch in range(100):
        model.train()
        epoch_loss = 0.0
        for base, seq, mask, local, broad, target in loader:
            optimizer.zero_grad()
            prediction, _ = model(base, seq, mask, local, broad)
            loss = criterion(prediction, target)
            loss.backward()
            optimizer.step()
            epoch_loss += loss.item() * len(base)
        epoch_loss /= len(train)
        if epoch_loss < best_loss - 1e-5:
            best_loss = epoch_loss
            best_state = copy.deepcopy(model.state_dict())
            wait = 0
        else:
            wait += 1
            if wait >= 12:
                break
    model.load_state_dict(best_state)
    model.eval()
    with torch.no_grad():
        pred_scaled = model(
            torch.tensor(test_base, dtype=torch.float32),
            torch.tensor(test_seq, dtype=torch.float32),
            torch.tensor(test_mask, dtype=torch.bool),
            torch.tensor(test_local, dtype=torch.float32),
            torch.tensor(test_broad, dtype=torch.float32),
        )[0].numpy().ravel()
    pred = target_scaler.inverse_transform(pred_scaled.reshape(-1, 1)).ravel()
    return pred


def run_baseline(model_name, model, train_x, train_y, test_x):
    model.fit(train_x, train_y)
    return model.predict(test_x)


def main():
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA_PATH)
    df = df.dropna(subset=BASE_FEATURES + ["LST", "lon", "lat", "grid_id"]).copy()
    df["lat_bin"] = pd.cut(df["lat"], bins=5, labels=False)

    seeds = [42, 43, 44, 45, 46]
    all_results = []
    predictions = []
    gkf = GroupKFold(n_splits=5)

    for seed in seeds:
        seed_everything(seed)
        for fold, (train_idx, test_idx) in enumerate(
            gkf.split(df, df["LST"], groups=df["lat_bin"]), start=1
        ):
            train = df.iloc[train_idx].copy()
            test = df.iloc[test_idx].copy()
            train_y = train["LST"].to_numpy(dtype=np.float32)
            test_y = test["LST"].to_numpy(dtype=np.float32)

            base_scaler = StandardScaler()
            train_x = base_scaler.fit_transform(train[BASE_FEATURES])
            test_x = base_scaler.transform(test[BASE_FEATURES])

            original_model = train_original(train_x, train_y, seed)
            original_model.eval()
            with torch.no_grad():
                original_pred = original_model(
                    torch.tensor(test_x, dtype=torch.float32)
                ).numpy().ravel()

            improved_pred = train_improved(train, train_y, test, seed)

            baseline_configs = [
                ("RandomForest", RandomForestRegressor(n_estimators=300, max_depth=15, min_samples_leaf=2, random_state=seed, n_jobs=-1)),
                ("GradientBoosting", GradientBoostingRegressor(n_estimators=200, max_depth=4, learning_rate=0.05, random_state=seed)),
                ("XGBoost", XGBRegressor(n_estimators=300, max_depth=6, learning_rate=0.05, random_state=seed, n_jobs=-1)),
            ]
            model_predictions = {"OriginalSTTN": original_pred, "AM-STTN": improved_pred}
            for name, model in baseline_configs:
                model_predictions[name] = run_baseline(name, model, train_x, train_y, test_x)

            for model_name, pred in model_predictions.items():
                result = {"seed": seed, "fold": fold, "model": model_name}
                result.update(metrics(test_y, pred))
                all_results.append(result)
                pred_rows = test[["grid_id", "Year", "lat", "lon", "LST"]].copy()
                pred_rows["prediction"] = pred
                pred_rows["seed"] = seed
                pred_rows["fold"] = fold
                pred_rows["model"] = model_name
                predictions.append(pred_rows)

            print(f"seed={seed} fold={fold} complete")

    results = pd.DataFrame(all_results)
    results.to_csv(RESULTS_DIR / "spatial_fold_seed_metrics.csv", index=False)
    prediction_df = pd.concat(predictions, ignore_index=True)
    prediction_df.to_csv(RESULTS_DIR / "spatial_predictions.csv", index=False)

    summary = results.groupby(["model", "seed"]).agg(
        MAE=("MAE", "mean"),
        RMSE=("RMSE", "mean"),
        R2=("R2", "mean"),
    ).reset_index()
    summary.to_csv(RESULTS_DIR / "seed_mean_metrics.csv", index=False)

    aggregate = results.groupby("model").agg(
        MAE_mean=("MAE", "mean"),
        MAE_std=("MAE", "std"),
        RMSE_mean=("RMSE", "mean"),
        RMSE_std=("RMSE", "std"),
        R2_mean=("R2", "mean"),
        R2_std=("R2", "std"),
    ).reset_index()
    aggregate.to_csv(RESULTS_DIR / "model_aggregate_metrics.csv", index=False)
    (RESULTS_DIR / "run_config.json").write_text(
        json.dumps({
            "seeds": seeds,
            "folds": 5,
            "features": BASE_FEATURES,
            "group": "lat_bin",
            "model": "Adaptive Multi-Scale Spatio-Temporal Attention Network",
            "spatial_radii_km": [1.0, 5.0],
            "temporal_max_steps": 6,
        }, indent=2),
        encoding="utf-8",
    )
    print(results.groupby("model")[["MAE", "RMSE", "R2"]].agg(["mean", "std"]).to_string())


if __name__ == "__main__":
    main()
