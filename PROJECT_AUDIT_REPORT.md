# Project Audit Report

**Audit scope:** Complete workspace inventory, with source files in the repository and the existing virtual environment excluded from project-file counts.

**Audit date:** 2026-12-14

## 1. Project structure

| Directory | Purpose |
|---|---|
| `01_data/master/` | Primary tabular master dataset |
| `01_data/processed/` | Processed grid CSV and shapefile |
| `01_data/raw/boundaries/` | District, GADM, GeoJSON, and archive boundary inputs |
| `01_data/raw/socioeconomic/` | Annual city-wide population and density table |
| `02_code/gee/` | Three Google Earth Engine export scripts |
| `02_code/python/` | Boundary, grid, zonal, analysis, ML, prediction, and impact scripts |
| `03_results/` | Tables, maps, figures, model files, predictions, and STTN audit outputs |
| `04_thesis/` | Thesis chapters and consolidated draft material |
| `05_docs/` | Daily and impact summaries |
| `proposed_architecture/` | Spatial experiments and proposed neural-network implementations |

## 2. Dataset inventory

### Tabular data

- `01_data/master/dhaka_green_space_master.csv`
  - Shape: 37,890 rows x 10 columns
  - Six-year panel: 2000, 2005, 2010, 2015, 2020, 2025
  - Unique grid cells: 6,315
  - Duplicate `(grid_id, Year)` rows: 0
  - Missing: `NDVI` 120, `NDBI` 120, `LST` 120, `LST_Night` 28,164

### Spatial data

- `01_data/processed/dhaka_grid_500m.shp`: 6,315 records
- CRS: `EPSG:32646`
- Geometry types: 6,288 polygons and 27 multipolygons
- Calculated projected area: approximately 1,477.77 km2
- Minimum individual area: 0.000000003 km2
- Maximum individual area: 0.25 km2
- Mean individual area: 0.2340 km2
- The grid is not composed of equal-area cells: edge/clip geometry varies.

### Boundary data

- `01_data/raw/boundaries/dhaka_district.shp`
- `01_data/raw/boundaries/dhaka_simple.geojson`
- `01_data/raw/boundaries/dhaka_boundary.zip`
- `01_data/raw/boundaries/dhaka_boundary_shp.zip`
- GADM Level 0-4 shapefiles

### Socioeconomic data

- `01_data/raw/socioeconomic/dhaka_population.csv`
- Contains only six city-wide/year-wide population and density values.
- It does not contain a genuinely gridded population surface.
- The master dataset repeats each annual population value in every grid row.

## 3. Processing and model workflow

1. GEE scripts export Landsat NDVI, NDBI, daytime LST, and MODIS nighttime LST.
2. Zonal/grid processing creates approximately 500 m grid values and merge products.
3. The master CSV combines NDVI, NDBI, LST, nighttime LST, coordinates, population, and density.
4. Statistical scripts create descriptive and correlation products.
5. ML scripts train Random Forest, XGBoost, and Gradient Boosting to predict LST.
6. Proposed STTN scripts perform spatial experiments and train PyTorch neural-network variants.
7. 2030 scripts construct future-feature values and predict LST.
8. Health and economic scripts translate assumed heat exposure coefficients into illustrative impacts.

## 4. Existing results

- Annual NDVI, NDBI, and daytime LST statistics are present in `03_results/tables/descriptive_by_year.csv`.
- Random-split model comparison values are present in `03_results/tables/model_comparison.csv`.
- The existing STTN audit explicitly identifies and removes target-neighbor leakage in its report.
- Leakage-safe spatial experiment code exists in `proposed_architecture/run_spatial_experiments.py`.
- 2030 prediction outputs exist in `03_results/prediction_2030.csv`.
- Health and economic outputs exist in `03_results/tables/`.
- Maps and figures exist in `03_results/maps/`, `03_results/figures/`, and `03_results/visualizations/`.

## 5. Missing files and reproducibility gaps

- No original Landsat GeoTIFF exports are present in the repository.
- No NDBI or NDVI source rasters are present.
- No zonal-statistics export metadata or GEE task logs are present.
- No original image acquisition-date, scene-list, or valid-observation-count output is present.
- No raw nighttime-LST source rasters are present.
- No genuine gridded population raster is present.
- No archived random seed, fold metrics, package environment lock, or complete model-training log is present for every result.
- The repository includes multiple competing 2030 scripts and model products; the final script that generated each saved output cannot be established uniquely.

## 6. Year-wise verified tabular statistics

| Year | NDVI mean | NDVI n | NDBI mean | NDBI n | Day LST mean (C) | Day LST n | Night LST mean (C) | Night LST n |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2000 | 0.159833 | 6295 | -0.056472 | 6295 | 25.046005 | 6295 | 14.778267 | 1621 |
| 2005 | 0.152961 | 6295 | -0.065082 | 6295 | 24.591662 | 6295 | 16.097342 | 1621 |
| 2010 | 0.099671 | 6295 | -0.054298 | 6295 | 24.525840 | 6295 | 14.743616 | 1621 |
| 2015 | 0.171575 | 6295 | -0.072285 | 6295 | 25.589731 | 6295 | 15.640487 | 1621 |
| 2020 | 0.175676 | 6295 | -0.070812 | 6295 | 25.111903 | 6295 | 14.934938 | 1621 |
| 2025 | 0.176651 | 6295 | -0.066468 | 6295 | 26.281774 | 6295 | 16.716568 | 1621 |

There are 20 missing rows per year for NDVI, NDBI, and daytime LST. Nighttime LST has 4,694 observations in 2000 and 1621 observations in each year; the large 28,164 missing count reflects sparse coverage rather than one year having all 6315 observations.

## 7. 2010 NDVI anomaly

The 2010 mean NDVI is 0.099671, compared with 0.152961 in 2005 and 0.171575 in 2015. This is a clear tabular anomaly but cannot yet be attributed to a processing error because:

- Original Landsat rasters, scene lists, acquisition dates, seasonal composite metadata, and valid-pixel counts are missing.
- The GEE scripts use a December-February seasonal window and use Landsat 5 for 2010.
- The scripts export NDVI directly from `normalizedDifference` without showing an explicit Collection 2 reflectance scale/offset conversion.
- The master CSV contains 6,295 valid 2010 NDVI values, with 20 missing rows, so missingness alone is not an adequate explanation.

The 2010 value must be retained as an observed/calculated project result until original source products and exports are available for independent rerunning.

## 8. Google Earth Engine audit

### Collection and sensor selection

- `01_export_low_size.js` uses Collection 2 Landsat 5/7 and 8/9, with year-specific band selection.
- `02_export_seasonal.js` uses Landsat 5/7 and 8/9.
- `03_export_masked.js` uses Landsat 5 for years before 2013 and Landsat 8 from 2013 onward.

### Masking

- The pixel-masked script includes QA_PIXEL fill, cloud, dilated cloud, and cloud-shadow tests.
- Its fill mask is described in comments but does not explicitly test the fill bit in the `maskL57` and `maskL89` functions.
- Scene-level `CLOUD_COVER` filtering is not equivalent to pixel QA validation.

### Reflectance scaling

- The scripts do not explicitly apply `DN * 0.0000275 - 0.2` before NDVI/NDBI.
- The NDVI/NDBI calculations use raw GEE Collection 2 band images.
- GEE band normalized-difference behavior must be interpreted against the actual Collection 2 export state; explicit scale/offset application is required for a fully traceable and reproducible script.

### Temperature scaling

- `03_export_masked.js` applies `ST_B6` or `ST_B10 * 0.00341802 + 149.0 - 273.15`.
- This is the Collection 2 temperature conversion structure, but it must be verified against each product-specific band and original execution.
- The scripts do not include a fill-pixel mask for temperature bands.
- Nighttime MODIS values are scaled by `0.02` and converted from Kelvin to Celsius.

## 9. Machine-learning integrity

### Verified problems

- `final_spatial_validation.py` and several proposed scripts create `LST_neighbor` and `NDBI_neighbor` using `df.groupby('Year')['LST'].shift(1)` or equivalent row shifts.
- These are not verified spatial neighbours.
- The legacy lag features are created before cross-validation in many scripts, allowing validation observations to affect validation features.
- Random-split ML in `11_machine_learning.py` must not be described as spatial validation.
- Basic feed-forward STTN scripts cannot be described as genuine spatiotemporal models solely from their names.

### Partial safeguards

- `run_spatial_experiments.py` computes spatial aggregates from training rows using Haversine distance and GroupKFold groups based on latitude bins.
- Preprocessing is fitted inside the fold.
- Temporal sequences are built from training history and test rows are handled with a concatenated train/test source; this requires dedicated validation review because test-year history can cross temporal boundaries.
- The script has not been rerun and the saved fold/seed metrics were not recomputed in this audit.

### Existing model values

The saved `03_results/tables/model_comparison.csv` reports:

| Model | MAE | RMSE | R2 |
|---|---:|---:|---:|
| Random Forest | 0.685136 | 0.926532 | 0.731618 |
| XGBoost | 0.680962 | 0.911523 | 0.740242 |
| Gradient Boosting | 0.682888 | 0.910326 | 0.740924 |

These values are consistent with the current random-split script. They are not spatial-validation estimates and should not be presented as fold-level verified results.

## 10. Population and grid validation

- The grid has 6,315 records and is clipped in some places, so cell areas are not uniform.
- The city-wide population CSV contains only 10.5 to 23.0 million for 2000-2025.
- Those values are repeated across every grid row in the master data.
- Repeated city-wide values must not be described as grid-level population estimates.
- No original gridded population dataset was found.

## 11. 2030 scenario integrity

- The 2030 scripts use 2025 values, empirical 2000-2025 trends, population assumptions, and ML extrapolation.
- `13_predict_2030_fixed.py` adds a separate empirical LST trend adjustment after model prediction, creating a possible double application of temporal trend signal.
- `14_predict_2030_full.py` performs year-level and grid-level imputation and retrains on filled data, while also applying a trend adjustment.
- `12_predict_2030.py` uses a bootstrap of repeated prediction-row resampling that estimates feature-row sampling uncertainty, not model extrapolation uncertainty.
- No temporal holdout/backtest was found in the saved reproducible outputs.
- 2030 NDVI or green-space area is not scientifically established by a validated model.

## 12. Health and economic component

The component is scientifically important but remains exploratory and assumption-based:

- Health calculations use a 30 C threshold and unverified local values of 2% mortality, 1% hospitalization, and 5% ED-visit increases per degree.
- Baseline health rates are not tied to verifiable Dhaka-specific source records in the repository.
- Economic calculations mix literature references with local placeholders and assumptions.
- Population is uniformly distributed across grid cells rather than measured at grid level.
- LST is used as human exposure without a published Dhaka-specific LST-to-air-temperature or exposure-response relationship.
- Economic values are not observed financial losses.

The existing output must be retained only with the exact disclaimer required in the project brief.

## 13. Critical problems

1. **CRITICAL — Spatial ML leakage:** legacy neighbor features derive from observed target values before fold-safe feature construction.
2. **CRITICAL — Data-source reproducibility:** original satellite rasters and GEE export metadata are missing.
3. **CRITICAL — Population misrepresentation:** city-wide population is repeated for every grid cell.
4. **HIGH — 2010 anomaly:** 2010 NDVI is an outlier and remains unverified.
5. **HIGH — 2030 duplication:** trend-adjusted prediction scripts may apply trends inconsistently.
6. **HIGH — Health/economic assumptions:** coefficients and baseline rates lack complete source URLs and local validation.
7. **MEDIUM — Boundary definition:** district, city, GeoJSON, and GEE asset boundaries need reconciliation.
8. **MEDIUM — Cell-area reporting:** edge-clipped cells must not be assigned uniform area.

## 14. Corrections possible with current files

- Canonicalize existing tabular NDVI, NDBI, LST, and nighttime-LST statistics.
- Implement and rerun a leakage-safe spatial model comparison with training-fold preprocessing.
- Compute actual projected grid areas and city area totals.
- Produce a 2030 LST scenario with clearly labeled methodology and uncertainty.
- Correct population interpretation and remove false grid-level-population claims.
- Audit and document all health/economic assumptions.
- Create a reproducible final model comparison only for executed and verifiable experiments.
- Produce an honest research-paper draft with unverified elements explicitly labeled.

## 15. Corrections requiring missing inputs

- Independent 2010 NDVI correction: requires original Landsat Collection 2 rasters or GEE task outputs, scene/acquisition metadata, and export logs.
- Satellite result reproduction: requires original GeoTIFFs or GEE access and rerunnable export settings.
- Spatially resolved population assessment: requires a genuine gridded population dataset.
- Locally validated health outcomes: requires Bangladesh/Dhaka health surveillance data and a supported exposure-response model.
- Dhaka-specific economic validation: requires locally validated wage, tariff, productivity, and health-cost data.

