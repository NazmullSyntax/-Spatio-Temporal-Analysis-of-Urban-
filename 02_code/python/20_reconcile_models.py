"""Reconcile executed random-split and spatial-spit model evidence."""

from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split, GroupKFold
from xgboost import XGBRegressor


ROOT = Path(__file__).resolve().parents[2]
MASTER = ROOT / "01_data" / "master" / "dhaka_green_space_master.csv"
OUTPUT = ROOT / "06_final_output"


def clean_features(df):
    features = ["NDVI", "NDBI", "LST_Night", "Population", "Year"]
    available = df.dropna(subset=features + ["LST", "lon", "lat", "grid_id"]).copy()
    return available, features


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(MASTER)
    df, features = clean_features(df)
    X = df[features]
    y = df["LST"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42
    )
    models = {
        "Random Forest": RandomForestRegressor(
            n_estimators=100, max_depth=15, random_state=42, n_jobs=-1
        ),
        "XGBoost": XGBRegressor(
            n_estimators=100, max_depth=6, learning_rate=0.1, random_state=42,
            n_jobs=-1
        ),
        "Gradient Boosting": GradientBoostingRegressor(
            n_estimators=100, max_depth=5, learning_rate=0.1, random_state=42
        ),
    }

    random_rows = []
    for name, model in models.items():
        model.fit(X_train, y_train)
        pred = model.predict(X_test)
        random_rows.append({
            "Model": name,
            "Dataset_version": "master_csv_clean_dropna",
            "Feature_set": "|".join(features),
            "Validation_method": "Random 80/20 split",
            "Number_of_folds": 1,
            "R2": r2_score(y_test, pred),
            "RMSE": np.sqrt(mean_squared_error(y_test, pred)),
            "MAE": mean_absolute_error(y_test, pred),
            "Mean_performance": r2_score(y_test, pred),
            "Standard_deviation": np.nan,
            "Verification_status": "VERIFIED_THIS_RUN",
            "Samples": len(df),
        })
    random_df = pd.DataFrame(random_rows)

    df["lat_bin"] = pd.cut(df["lat"], bins=5, labels=False)
    gkf = GroupKFold(n_splits=5)
    spatial_rows = []
    for name, model_template in models.items():
        fold_scores = []
        for fold, (train_idx, test_idx) in enumerate(
            gkf.split(X, y, groups=df["lat_bin"]), start=1
        ):
            model = type(model_template)(**model_template.get_params())
            model.fit(X.iloc[train_idx], y.iloc[train_idx])
            pred = model.predict(X.iloc[test_idx])
            fold_scores.append({
                "Fold": fold,
                "R2": r2_score(y.iloc[test_idx], pred),
                "RMSE": np.sqrt(mean_squared_error(y.iloc[test_idx], pred)),
                "MAE": mean_absolute_error(y.iloc[test_idx], pred),
                "Train_rows": len(train_idx),
                "Validation_rows": len(test_idx),
            })
        fold_df = pd.DataFrame(fold_scores)
        spatial_rows.append({
            "Model": name,
            "Dataset_version": "master_csv_clean_dropna",
            "Feature_set": "|".join(features),
            "Validation_method": "5-fold GroupKFold by latitude bin",
            "Number_of_folds": 5,
            "R2": fold_df["R2"].mean(),
            "RMSE": fold_df["RMSE"].mean(),
            "MAE": fold_df["MAE"].mean(),
            "Mean_performance": fold_df["R2"].mean(),
            "Standard_deviation": fold_df["R2"].std(ddof=1),
            "Verification_status": "VERIFIED_THIS_RUN",
            "Samples": len(df),
        })
        fold_df.insert(0, "Model", name)
        fold_df.to_csv(OUTPUT / f"spatial_fold_metrics_{name.lower().replace(' ', '_')}.csv", index=False)

    final_df = pd.concat([random_df, pd.DataFrame(spatial_rows)], ignore_index=True)
    final_df.to_csv(ROOT / "FINAL_MODEL_COMPARISON.csv", index=False)
    final_df.to_csv(OUTPUT / "FINAL_MODEL_COMPARISON.csv", index=False)
    print(final_df.to_string(index=False))


if __name__ == "__main__":
    main()
