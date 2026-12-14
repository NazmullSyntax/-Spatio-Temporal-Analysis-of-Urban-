"""Generate a documented 2030 LST scenario and 2025 temporal backtest."""

from pathlib import Path
import json

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


ROOT = Path(__file__).resolve().parents[2]
MASTER = ROOT / "01_data" / "master" / "dhaka_green_space_master.csv"
OUTPUT = ROOT / "06_final_output"
FEATURES = ["NDVI", "NDBI", "LST_Night", "Population", "Year"]


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(MASTER).dropna(
        subset=FEATURES + ["LST", "lon", "lat", "grid_id"]
    ).copy()

    train = df[df["Year"] <= 2020].copy()
    holdout = df[df["Year"] == 2025].copy()
    model = GradientBoostingRegressor(
        n_estimators=100, max_depth=5, learning_rate=0.1, random_state=42
    )
    model.fit(train[FEATURES], train["LST"])
    holdout_pred = model.predict(holdout[FEATURES])

    backtest = pd.DataFrame({
        "grid_id": holdout["grid_id"].to_numpy(),
        "Year": holdout["Year"].to_numpy(),
        "Observed_LST": holdout["LST"].to_numpy(),
        "Predicted_LST": holdout_pred,
    })
    backtest.to_csv(OUTPUT / "2025_temporal_holdout_predictions.csv", index=False)

    backtest_metrics = {
        "Method": "Train through 2020; hold out 2025",
        "Training_samples": int(len(train)),
        "Holdout_samples": int(len(holdout)),
        "Features": "|".join(FEATURES),
        "R2": float(r2_score(holdout["LST"], holdout_pred)),
        "RMSE": float(np.sqrt(mean_squared_error(holdout["LST"], holdout_pred))),
        "MAE": float(mean_absolute_error(holdout["LST"], holdout_pred)),
        "Model": "Gradient Boosting",
    }
    pd.DataFrame([backtest_metrics]).to_csv(
        OUTPUT / "2030_scenario_backtest.csv", index=False
    )

    all_cells = df[df["Year"] == 2025].copy().set_index("grid_id")
    scenario = all_cells.copy()

    # Project only the variables that have a defensible cell-level trend in the existing data.
    ndvi_2000 = df[df["Year"] == 2000].set_index("grid_id")["NDVI"]
    ndvi_2025 = df[df["Year"] == 2025].set_index("grid_id")["NDVI"]
    ndbi_2000 = df[df["Year"] == 2000].set_index("grid_id")["NDBI"]
    ndbi_2025 = df[df["Year"] == 2025].set_index("grid_id")["NDBI"]
    night_2000 = df[df["Year"] == 2000].set_index("grid_id")["LST_Night"]
    night_2025 = df[df["Year"] == 2025].set_index("grid_id")["LST_Night"]

    common_ndvi = ndvi_2000.dropna().index.intersection(ndvi_2025.dropna().index)
    common_ndbi = ndbi_2000.dropna().index.intersection(ndbi_2025.dropna().index)
    common_night = night_2000.dropna().index.intersection(night_2025.dropna().index)

    ndvi_rates = ((ndvi_2025.loc[common_ndvi] - ndvi_2000.loc[common_ndvi]) / 25)
    ndbi_rates = ((ndbi_2025.loc[common_ndbi] - ndbi_2000.loc[common_ndbi]) / 25)
    night_rates = ((night_2025.loc[common_night] - night_2000.loc[common_night]) / 25)

    scenario["NDVI"] = scenario["NDVI"] + ndvi_rates.reindex(scenario.index).fillna(0) * 5
    scenario["NDBI"] = scenario["NDBI"] + ndbi_rates.reindex(scenario.index).fillna(0) * 5
    scenario["LST_Night"] = scenario["LST_Night"] + night_rates.reindex(scenario.index).fillna(0) * 5
    scenario["Population"] = 25_000_000
    scenario["Year"] = 2030

    scenario_pred = model.predict(scenario[FEATURES])
    scenario["LST_2030_pred"] = scenario_pred
    scenario.reset_index()[[
        "grid_id", "lon", "lat", "NDVI", "NDBI", "LST_Night",
        "Population", "Year", "LST_2030_pred"
    ]].to_csv(OUTPUT / "prediction_2030.csv", index=False)

    # A simple model uncertainty bound uses holdout RMSE, not a probabilistic climate projection.
    holdout_rmse = backtest_metrics["RMSE"]
    mean_2030 = scenario["LST_2030_pred"].mean()
    scenario_summary = {
        "Baseline_year": 2025,
        "Scenario_year": 2030,
        "Cell_count": int(len(scenario)),
        "2025_observed_mean_LST_C": float(all_cells["LST"].mean()),
        "2030_model_mean_LST_C": float(mean_2030),
        "2030_model_min_LST_C": float(scenario["LST_2030_pred"].min()),
        "2030_model_max_LST_C": float(scenario["LST_2030_pred"].max()),
        "Scenario_mean_change_C": float(mean_2030 - all_cells["LST"].mean()),
        "Holdout_RMSE_C": float(holdout_rmse),
        "Illusory_population_note": "25,000,000 is a city-wide 2030 assumption repeated across grid rows.",
        "No_green_space_area_forecast": True,
    }
    (OUTPUT / "2030_scenario_summary.json").write_text(
        json.dumps(scenario_summary, indent=2),
        encoding="utf-8",
    )

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.hist(all_cells["LST"].dropna(), bins=50, alpha=0.6, density=True, label="2025 observed")
    ax.hist(scenario["LST_2030_pred"], bins=50, alpha=0.6, density=True, label="2030 model scenario")
    ax.set_title("Daytime Land Surface Temperature Distribution")
    ax.set_xlabel("Land Surface Temperature (C)")
    ax.set_ylabel("Density")
    ax.legend()
    ax.grid(alpha=0.25)
    ax.text(
        0.01,
        -0.16,
        "Method: Gradient Boosting; 2030 features extrapolated from 2025 and observed 2000-2025 trends.",
        transform=ax.transAxes,
        fontsize=8,
    )
    fig.tight_layout()
    fig.savefig(OUTPUT / "lst_2025_vs_2030_corrected.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    print(json.dumps(backtest_metrics, indent=2))
    print(json.dumps(scenario_summary, indent=2))


if __name__ == "__main__":
    main()
