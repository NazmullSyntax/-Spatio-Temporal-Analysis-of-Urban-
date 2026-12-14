"""Create publication-quality figures from existing corrected CSV and spatial outputs."""

from pathlib import Path

import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[2]
FINAL = ROOT / "06_final_output"
FIGURES = FINAL / "publication_figures"
FIGURES.mkdir(parents=True, exist_ok=True)


def style_axes(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", alpha=0.25)


def main():
    annual = pd.read_csv(FINAL / "year_descriptive_statistics.csv")

    fig, ax = plt.subplots(figsize=(8.5, 5))
    ax.plot(annual["Year"], annual["NDVI_mean"], marker="o", linewidth=2, color="#2A7F62")
    ax.scatter([2010], [annual.loc[annual["Year"] == 2010, "NDVI_mean"].iloc[0]],
               s=90, facecolor="white", edgecolor="crimson", linewidth=2, zorder=4)
    ax.annotate("Unverified 2010 anomaly",
                xy=(2010, annual.loc[annual["Year"] == 2010, "NDVI_mean"].iloc[0]),
                xytext=(2010, 0.20), arrowprops={"arrowstyle": "->", "color": "crimson"},
                ha="center", color="crimson")
    ax.set(title="Mean NDVI by Year",
           xlabel="Year", ylabel="Mean NDVI")
    style_axes(ax)
    ax.text(0.01, -0.16,
            "Source: master dataset. 2010 value unchanged; original raster verification unavailable.",
            transform=ax.transAxes, fontsize=8)
    fig.tight_layout()
    fig.savefig(FIGURES / "publication_ndvi_trend.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8.5, 5))
    ax.plot(annual["Year"], annual["NDBI_mean"], marker="o", linewidth=2, color="#A64B00")
    ax.set(title="Mean NDBI by Year",
           xlabel="Year", ylabel="Mean NDBI")
    style_axes(ax)
    ax.text(0.01, -0.16,
            "Source: master dataset. NDBI is a spectral built-up indicator, not a measured land-cover area.",
            transform=ax.transAxes, fontsize=8)
    fig.tight_layout()
    fig.savefig(FIGURES / "publication_ndbi_trend.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8.5, 5))
    ax.plot(annual["Year"], annual["LST_mean"], marker="o", linewidth=2, color="#C73E1D")
    ax.set(title="Mean Daytime Land Surface Temperature",
           xlabel="Year", ylabel="Mean daytime LST (°C)")
    style_axes(ax)
    ax.text(0.01, -0.16,
            "Source: master dataset. Satellite-derived LST is not equivalent to human-level air temperature.",
            transform=ax.transAxes, fontsize=8)
    fig.tight_layout()
    fig.savefig(FIGURES / "publication_daytime_lst_trend.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    models = pd.read_csv(ROOT / "FINAL_MODEL_COMPARISON.csv")
    random = models[models["Validation_method"] == "Random 80/20 split"].copy()
    spatial = models[models["Validation_method"] == "5-fold GroupKFold by latitude bin"].copy()

    fig, ax = plt.subplots(figsize=(9, 5.5))
    x = range(len(random))
    width = 0.36
    ax.bar([i - width / 2 for i in x], random["R2"], width,
           label="Random 80/20", color="#7D9AC0")
    ax.bar([i + width / 2 for i in x], spatial["R2"], width,
           label="Latitude-binned 5-fold spatial", color="#4C956C")
    ax.set_xticks(list(x), random["Model"])
    ax.set_ylim(0, 1)
    ax.set(title="Model R² by Validation Method",
           ylabel="R²")
    ax.legend(frameon=False)
    style_axes(ax)
    ax.text(0.01, -0.16,
            "Source: FINAL_MODEL_COMPARISON.csv. Random and spatial estimates use 9,726 complete-feature rows.",
            transform=ax.transAxes, fontsize=8)
    fig.tight_layout()
    fig.savefig(FIGURES / "publication_model_validation.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    scenario = pd.read_csv(FINAL / "prediction_2030.csv")
    baseline = pd.read_csv(ROOT / "01_data" / "master" / "dhaka_green_space_master.csv")
    baseline_2025 = baseline[(baseline["Year"] == 2025)].dropna(subset=["LST"])

    fig, ax = plt.subplots(figsize=(8.5, 5))
    ax.hist(baseline_2025["LST"], bins=50, alpha=0.55, density=True,
            label="2025 observed", color="#5A7D9A")
    ax.hist(scenario["LST_2030_pred"], bins=50, alpha=0.55, density=True,
            label="2030 model scenario", color="#C73E1D")
    ax.set(title="Daytime LST Distribution: 2025 and 2030",
           xlabel="Land surface temperature (°C)", ylabel="Density")
    ax.legend(frameon=False)
    style_axes(ax)
    ax.text(0.01, -0.16,
            "Method: Gradient Boosting temporal scenario. LST projection is not a validated green-space forecast.",
            transform=ax.transAxes, fontsize=8)
    fig.tight_layout()
    fig.savefig(FIGURES / "publication_2030_lst_scenario.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    economic = pd.read_csv(ROOT / "03_results" / "tables" / "economic_burden_2030.csv")
    fig, ax = plt.subplots(figsize=(8.5, 5))
    colors = ["#82A4C3", "#82A4C3", "#CFA15B", "#6B5B95"]
    ax.bar(economic["Category"], economic["Cost_USD"] / 1_000_000, color=colors)
    ax.set(title="Exploratory 2030 Economic Scenario",
           xlabel="Category", ylabel="Indicative cost (million USD/year)")
    style_axes(ax)
    ax.text(0.01, -0.16,
            "Assumption-based only. Values are not observed Dhaka health or economic losses.",
            transform=ax.transAxes, fontsize=8)
    fig.tight_layout()
    fig.savefig(FIGURES / "publication_exploratory_economic.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    boundary = gpd.read_file(ROOT / "01_data" / "raw" / "boundaries" / "dhaka_district.shp")
    grid = gpd.read_file(ROOT / "01_data" / "processed" / "dhaka_grid_500m.shp")
    boundary_wgs84 = boundary.to_crs("EPSG:4326")
    fig, ax = plt.subplots(figsize=(7.5, 8))
    boundary_wgs84.plot(ax=ax, facecolor="#E7EEE7", edgecolor="#34495E", linewidth=1.3)
    grid.to_crs("EPSG:4326").boundary.plot(ax=ax, color="#90A4AE", linewidth=0.05, alpha=0.25)
    ax.set(title="Study Area Boundary and Spatial Grid",
           xlabel="Longitude", ylabel="Latitude")
    ax.set_aspect("equal")
    ax.grid(alpha=0.2)
    ax.text(0.01, -0.12,
            "Boundary: project Dhaka district shapefile. Grid: 500 m target grid in EPSG:32646; displayed in WGS84.",
            transform=ax.transAxes, fontsize=8)
    fig.tight_layout()
    fig.savefig(FIGURES / "publication_study_area_grid.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    print(FIGURES)


if __name__ == "__main__":
    main()
