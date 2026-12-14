# Project Change Log

## 2026-12-14

### Backup

- Created a timestamped Stage 2 backup: `backups/stage2_20261214_022756/`
- Backed up GEE scripts, Python scripts, existing results, master data, and population data.
- Original files were not reset or deleted.

### Satellite processing

- Added `02_code/gee/04_collection2_corrected.js`.
- The corrected script explicitly applies Collection 2 surface-reflectance scaling (`0.0000275`, `-0.2`) and separates that from thermal scaling (`0.00341802`, `149.0`, Kelvin-to-Celsius conversion).
- It uses QA_PIXEL fill, dilated cloud, cloud, cloud-shadow, and snow checks and a consistent December-February seasonal window.
- Original GEE scripts were preserved in `backups/stage2_20261214_022756/02_code/gee/`.
- The 2010 NDVI value was not adjusted because original rasters and scene metadata are unavailable.

### 2010 and descriptive statistics

- Added `02_code/python/19_generate_corrections.py`.
- Added year-level valid/missing counts and mean NDVI/NDBI/day-LST/night-LST output.
- Added `06_final_output/ndvi_2010_anomaly_investigation.csv` and an anomaly chart.
- No 2010 value was overwritten or fabricated.

### Machine-learning reconciliation

- Added `02_code/python/20_reconcile_models.py`.
- Reproduced random 80/20 split values for Random Forest, XGBoost, and Gradient Boosting.
- Reproduced five-fold latitude-bin spatial validation for the same three models.
- Spatial R2 is lower than random-split R2 and is reported separately.
- Existing neighbor/lag features were not used in this corrected comparison.

### Grid and population

- Generated clipped-cell area estimates in `EPSG:32646`.
- Calculated total projected clipped-grid area as 1477.768 km2.
- Documented that no gridded population raster exists.
- Documented that city-wide population values are repeated across grid rows.

### 2030 scenario

- Added `02_code/python/21_corrected_2030_scenario.py`.
- Added a temporal holdout: train through 2020 and hold out 2025.
- Generated a 2030 LST scenario without duplicate empirical trend adjustment.
- Added holdout RMSE uncertainty context and a single scenario summary.

### Health and economic interpretation

- Updated `17_health_impact.py` and `18_economic_impact.py` to prefer the corrected 2030 output.
- Added explicit exploratory-scenario and uniform-population disclaimers.
- Removed negative cooling-demand and productivity-loss outputs from a mean-decrease scenario.
- Existing health/economic files remain exploratory and are not locally validated.

### Validation

- Ran syntax compilation for correction scripts and health/economic scripts.
- Ran canonical data, grid, population, model, 2030, health, and economic reruns.
- Stopped the 5-seed PyTorch/spatial experiment after prolonged runtime; no STTN fold or seed metrics were added to the final comparison as verified results.

### Final manuscript preparation

- Added exact canonical table values to `FINAL_RESEARCH_PAPER.md`.
- Added annual, model, temporal-backtest, 2030, health, and economic tables.
- Preserved the required exploratory health/economic interpretation and limitations.
- Updated `README.md` and `FIGURE_TABLE_INVENTORY.md`.
- Updated `FINAL_PROJECT_QA_REPORT.md` with an automated cross-file numerical QA pass.

### Final manuscript improvement

- Expanded the literature review with verified DOI sources and official USGS,
  GEE, WHO, and IEA sources.
- Added study-area, formula, validation, and uncertainty sections.
- Added exact methodology formulas and clarified random, spatial, and temporal validation.
- Replaced unverified reference entries in the manuscript references section.
- Added `INCOMPLETE_REFERENCES.md` for source metadata still missing.
- Added `MANUSCRIPT_FINAL_REVIEW.md` for journal-submission blockers.
- Generated publication figures from existing annual CSV, model comparison,
  2030 CSV, economic CSV, boundary, and grid data without fabricating rasters.

