"""Project and spatial-fold audit for the Custom STTN experiment."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.model_selection import GroupKFold


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "01_data" / "master" / "dhaka_green_space_master.csv"
RESULTS_DIR = PROJECT_ROOT / "03_results" / "sttn_audit"


def summarize(values):
    values = np.asarray(values, dtype=float)
    values = values[np.isfinite(values)]
    return {
        "count": len(values),
        "mean": float(np.mean(values)) if len(values) else np.nan,
        "std": float(np.std(values, ddof=1)) if len(values) > 1 else np.nan,
        "min": float(np.min(values)) if len(values) else np.nan,
        "q25": float(np.quantile(values, 0.25)) if len(values) else np.nan,
        "median": float(np.quantile(values, 0.50)) if len(values) else np.nan,
        "q75": float(np.quantile(values, 0.75)) if len(values) else np.nan,
        "max": float(np.max(values)) if len(values) else np.nan,
    }


def add_legacy_neighbor_features(df):
    df = df.sort_values(["Year", "grid_id"]).copy()
    df["LST_neighbor"] = df.groupby("Year")["LST"].shift(1)
    df["NDBI_neighbor"] = df.groupby("Year")["NDBI"].shift(1)
    return df.dropna(subset=["LST_neighbor", "NDBI_neighbor"])


def main():
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA_PATH)
    original_required = ["NDVI", "NDBI", "LST", "LST_Night", "Population"]
    clean = df.dropna(subset=original_required).copy()
    clean["lat_bin"] = pd.cut(clean["lat"], bins=5, labels=False)

    fold_rows = []
    for fold, (train_idx, test_idx) in enumerate(
        GroupKFold(n_splits=5).split(
            clean,
            clean["LST"].to_numpy(),
            groups=clean["lat_bin"].to_numpy(),
        ),
        start=1,
    ):
        train = clean.iloc[train_idx]
        test = clean.iloc[test_idx]
        for split_name, split in [("train", train), ("validation", test)]:
            row = {
                "fold": fold,
                "split": split_name,
                "rows": len(split),
                "lat_min": split["lat"].min(),
                "lat_max": split["lat"].max(),
                "years": ",".join(map(str, sorted(split["Year"].unique()))),
                "grid_ids": split["grid_id"].nunique(),
            }
            for column in ["LST", "NDVI", "NDBI", "LST_Night", "Population"]:
                stats = summarize(split[column])
                for key, value in stats.items():
                    row[f"{column}_{key}"] = value
            fold_rows.append(row)

    fold_summary = pd.DataFrame(fold_rows)
    fold_summary.to_csv(RESULTS_DIR / "fold_distribution_summary.csv", index=False)

    legacy = add_legacy_neighbor_features(clean)
    legacy.to_csv(RESULTS_DIR / "legacy_target_neighbor_feature_audit.csv", index=False)

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    for fold in range(1, 6):
        test = clean[clean["lat_bin"] == fold - 1]
        axes[0].hist(test["LST"], bins=30, alpha=0.25, label=f"Fold {fold}")
        axes[1].hist(test["NDVI"], bins=30, alpha=0.25, label=f"Fold {fold}")
    axes[0].set_title("Validation LST by Spatial Fold")
    axes[0].set_xlabel("LST")
    axes[1].set_title("Validation NDVI by Spatial Fold")
    axes[1].set_xlabel("NDVI")
    axes[0].legend()
    plt.tight_layout()
    plt.savefig(RESULTS_DIR / "fold_target_feature_distributions.png", dpi=180)
    plt.close()

    report = [
        "# Project Audit",
        "",
        "## Dataset",
        f"- Master rows: {len(df):,}",
        f"- Unique grid cells: {df['grid_id'].nunique():,}",
        f"- Years: {', '.join(map(str, sorted(df['Year'].unique())))}",
        f"- Duplicate (Year, grid_id): {df.duplicated(['Year', 'grid_id']).sum():,}",
        f"- Original STTN clean rows (NDVI, NDBI, LST, LST_Night, Population): {len(clean):,}",
        "",
        "## Missing values",
        df.isna().sum().to_string(),
        "",
        "## Leakage-critical findings",
        "- `LST_neighbor` is created from observed `LST` with a same-year row shift.",
        "- The feature is created before spatial cross-validation, so validation targets can influence validation features and neighbor relationships.",
        "- `NDBI_neighbor` is also created by row shifting within year, rather than true spatial-neighbor aggregation.",
        "- `lat_bin` is derived before fitting, but this is not a validation information leak.",
        "- The random 80/20 training script is not the spatial-validation experiment.",
        "- Baseline random-split and STTN spatial-split metrics must not be compared as equivalent validation protocols.",
        "",
        "## Spatial fold summary",
        fold_summary.to_csv(index=False),
        "",
        "## Required correction",
        "All leakage-safe experiments must fit preprocessing and target-derived-neighbor features only from training rows. "
        "Where observed target neighbors are used, construct them inside each training fold; validation rows must not receive target-derived features.",
    ]
    (RESULTS_DIR / "project_audit_report.md").write_text(
        "\n".join(report),
        encoding="utf-8",
    )
    print(f"Wrote audit outputs to {RESULTS_DIR}")


if __name__ == "__main__":
    main()
