"""Generate corrected audit outputs without modifying original project data."""

from pathlib import Path
import json

import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[2]
MASTER = ROOT / "01_data" / "master" / "dhaka_green_space_master.csv"
GRID = ROOT / "01_data" / "processed" / "dhaka_grid_500m.shp"
OUTPUT = ROOT / "06_final_output"


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(MASTER)

    year_stats = df.groupby("Year").agg(
        rows=("grid_id", "size"),
        grid_cells=("grid_id", "nunique"),
        NDVI_valid=("NDVI", "count"),
        NDVI_missing=("NDVI", lambda s: s.isna().sum()),
        NDVI_mean=("NDVI", "mean"),
        NDVI_std=("NDVI", "std"),
        NDBI_valid=("NDBI", "count"),
        NDBI_missing=("NDBI", lambda s: s.isna().sum()),
        NDBI_mean=("NDBI", "mean"),
        NDBI_std=("NDBI", "std"),
        LST_valid=("LST", "count"),
        LST_missing=("LST", lambda s: s.isna().sum()),
        LST_mean=("LST", "mean"),
        LST_std=("LST", "std"),
        LST_Night_valid=("LST_Night", "count"),
        LST_Night_missing=("LST_Night", lambda s: s.isna().sum()),
        LST_Night_mean=("LST_Night", "mean"),
        LST_Night_std=("LST_Night", "std"),
    ).reset_index()
    year_stats.to_csv(OUTPUT / "year_descriptive_statistics.csv", index=False)

    anomaly = pd.DataFrame([
        {
            "Year": year,
            "NDVI_mean": row["NDVI_mean"],
            "NDVI_valid": row["NDVI_valid"],
            "NDVI_missing": row["NDVI_missing"],
        }
        for year, row in year_stats.set_index("Year").iterrows()
    ])
    anomaly.to_csv(OUTPUT / "ndvi_2010_anomaly_investigation.csv", index=False)

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(anomaly["Year"], anomaly["NDVI_mean"], marker="o", linewidth=2)
    ax.axvline(2010, color="crimson", linestyle="--", alpha=0.7)
    ax.annotate(
        "Unverified low value",
        xy=(2010, anomaly.loc[anomaly["Year"] == 2010, "NDVI_mean"].iloc[0]),
        xytext=(2010, 0.20),
        arrowprops={"arrowstyle": "->", "color": "crimson"},
        color="crimson",
    )
    ax.set_title("Observed Mean NDVI by Year")
    ax.set_xlabel("Year")
    ax.set_ylabel("Mean NDVI")
    ax.grid(alpha=0.25)
    ax.text(
        0.01,
        -0.16,
        "Source: existing project master CSV; 2010 remains unchanged pending original raster verification.",
        transform=ax.transAxes,
        fontsize=8,
    )
    fig.tight_layout()
    fig.savefig(OUTPUT / "ndvi_2010_anomaly.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    grid = gpd.read_file(GRID)
    grid_projected = grid.to_crs("EPSG:32646")
    area_km2 = grid_projected.geometry.area / 1_000_000
    grid_area = pd.DataFrame({
        "grid_id": grid["grid_id"],
        "area_km2": area_km2,
        "geometry_clipped": grid_projected.geometry.geom_type,
    })
    grid_area.to_csv(OUTPUT / "grid_actual_clipped_areas.csv", index=False)

    population = pd.read_csv(ROOT / "01_data" / "raw" / "socioeconomic" / "dhaka_population.csv")
    population["Population_is_grid_level"] = False
    population["Population_is_uniform_grid_assumption"] = False
    population["Interpretation"] = "City-wide annual population value repeated by merge script"
    population.to_csv(OUTPUT / "population_handling_audit.csv", index=False)

    master_population_check = df.groupby("Year").agg(
        grid_rows=("grid_id", "size"),
        unique_population=("Population", "nunique"),
        population_repeated=("Population", "first"),
        unique_density=("Density_per_km2", "nunique"),
    ).reset_index()
    master_population_check["Population_is_grid_level"] = False
    master_population_check.to_csv(OUTPUT / "population_grid_level_check.csv", index=False)

    summary = {
        "dataset_rows": int(len(df)),
        "unique_grid_cells": int(df["grid_id"].nunique()),
        "years": [int(x) for x in sorted(df["Year"].unique())],
        "duplicate_year_grid_rows": int(df.duplicated(["Year", "grid_id"]).sum()),
        "grid_crs": str(grid_projected.crs),
        "grid_clipped_area_km2": float(area_km2.sum()),
        "grid_min_area_km2": float(area_km2.min()),
        "grid_max_area_km2": float(area_km2.max()),
        "population_gridded": False,
        "population_source": "City-wide annual table; repeated across grid rows",
        "ndvi_2010_status": "NOT VERIFIABLE - original raster/scene metadata absent",
    }
    (OUTPUT / "correction_summary.json").write_text(
        json.dumps(summary, indent=2),
        encoding="utf-8",
    )

    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
