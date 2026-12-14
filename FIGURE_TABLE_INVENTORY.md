# Figure and Table Inventory

## Available verified or corrected outputs

| Item | File | Status | Figure/table note |
|---|---|---|---|
| Year descriptive statistics | `06_final_output/year_descriptive_statistics.csv` | VERIFIED from master CSV | NDVI, NDBI, daytime LST, nighttime LST |
| 2010 NDVI anomaly audit | `06_final_output/ndvi_2010_anomaly_investigation.csv` | VERIFIED observations / processing NOT VERIFIABLE | No value adjusted |
| 2010 NDVI anomaly chart | `06_final_output/ndvi_2010_anomaly.png` | SUPPORTED by master CSV | Existing project value only |
| Grid clipped-area table | `06_final_output/grid_actual_clipped_areas.csv` | VERIFIED using EPSG:32646 | Edge cells vary in area |
| Population handling table | `06_final_output/population_grid_level_check.csv` | VERIFIED | City-wide values repeated |
| Random-split model comparison | `FINAL_MODEL_COMPARISON.csv` | VERIFIED this rerun | Random split |
| Spatial-fold model comparison | `FINAL_MODEL_COMPARISON.csv` | VERIFIED this rerun | Latitude-bin 5-fold validation |
| Spatial fold metrics | `06_final_output/spatial_fold_metrics_*.csv` | VERIFIED this rerun | Fold-level values |
| Temporal backtest summary | `06_final_output/2030_scenario_backtest.csv` | VERIFIED this rerun | Train <=2020, hold out 2025 |
| 2030 LST scenario | `06_final_output/prediction_2030.csv` | MODEL-DERIVED SCENARIO | 1621 complete-feature cells |
| 2030 summary | `06_final_output/2030_scenario_summary.json` | MODEL-DERIVED SCENARIO | Explicit limitations |
| 2025 vs 2030 LST distribution | `06_final_output/lst_2025_vs_2030_corrected.png` | MODEL-DERIVED SCENARIO | Method note included |
| Health burden table | `03_results/tables/health_burden.csv` | EXPLORATORY / ASSUMPTION-BASED | Not observed outcomes |
| Economic burden table | `03_results/tables/economic_burden_2030.csv` | EXPLORATORY / ASSUMPTION-BASED | Not observed losses |

## Existing figures requiring reassessment

- `03_results/figures/temporal_trends.png`: supported by master table but 2010 should carry an anomaly label.
- `03_results/maps/prediction_2030_vs_2025.png`: legacy output; use only if clearly labeled as original/legacy and replaced with corrected 2030 output.
- `03_results/visualizations/STTN_4_Model_Comparison.png`: legacy performance; do not combine with corrected spatial metrics.
- `03_results/maps/health_exposure_maps.png`: exploratory, not validated exposure.

## Suggested publication tables

1. Satellite and source characteristics
2. Annual NDVI/NDBI/LST descriptive statistics
3. Grid area and population handling
4. Random-split model comparison
5. Spatial validation model comparison
6. Temporal 2025 holdout results
7. 2030 LST scenario summary
8. Health/economic assumption register

## Included in FINAL_RESEARCH_PAPER.md

1. Spatial and data characteristics
2. Annual descriptive statistics
3. Reconciled model comparison
4. Temporal 2025 holdout
5. 2030 LST scenario
6. Exploratory health scenario
7. Exploratory economic scenario

## New publication-quality figures

| Figure | File | Supported data |
|---|---|---|
| Study area boundary and 500 m grid | `06_final_output/publication_figures/publication_study_area_grid.png` | Project district shapefile and processed grid |
| NDVI temporal trend with 2010 anomaly | `06_final_output/publication_figures/publication_ndvi_trend.png` | Canonical year statistics |
| NDBI temporal trend | `06_final_output/publication_figures/publication_ndbi_trend.png` | Canonical year statistics |
| Daytime LST temporal trend | `06_final_output/publication_figures/publication_daytime_lst_trend.png` | Canonical year statistics |
| Random versus spatial model R² | `06_final_output/publication_figures/publication_model_validation.png` | Canonical model comparison |
| 2025 versus 2030 LST distributions | `06_final_output/publication_figures/publication_2030_lst_scenario.png` | Observed 2025 data and 2030 prediction CSV |
| Exploratory economic scenario | `06_final_output/publication_figures/publication_exploratory_economic.png` | Exploratory economic CSV |

No publication raster map is claimed for unavailable original NDVI, NDBI, or LST GeoTIFF data.
