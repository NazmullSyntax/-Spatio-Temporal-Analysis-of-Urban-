# Final Research Results

## Dataset

- 37,890 panel rows
- 6,315 unique grid cells
- Years: 2000, 2005, 2010, 2015, 2020, 2025
- No duplicate `(grid_id, Year)` records
- Master-data missing values: NDVI 120, NDBI 120, LST 120, LST_Night 28,164

## NDVI

The observed mean NDVI was 0.159833 in 2000, 0.152961 in 2005, 0.099671 in 2010, 0.171575 in 2015, 0.175676 in 2020, and 0.176651 in 2025.

The 2010 value is a visible anomaly. It was retained unchanged because original rasters, acquisition dates, scene lists, and valid-observation metadata are unavailable. No source-processing error has been confirmed.

## NDBI

The observed mean NDBI was -0.056472 in 2000, -0.065082 in 2005, -0.054298 in 2010, -0.073285 in 2015, -0.070812 in 2020, and -0.066468 in 2025.

## Daytime LST

The observed mean daytime LST was 25.0460 C in 2000, 24.5917 C in 2005, 24.5258 C in 2010, 25.5897 C in 2015, 25.1119 C in 2020, and 26.2818 C in 2025.

## Nighttime LST

Nighttime LST has sparse coverage. The observed annual means are available in `06_final_output/year_descriptive_statistics.csv`. Nighttime LST is not complete enough to support a 6,315-cell 2030 prediction without missing-data assumptions.

## Grid area and population

- Grid CRS: EPSG:32646
- Grid records: 6315
- Projected clipped-grid area: 1477.768 km2
- Clipped-cell areas are variable.
- The annual population table is city-wide and is repeated across every grid row.
- No gridded population dataset was found.

## Machine learning

### Random 80/20 split

| Model | R2 | RMSE | MAE |
|---|---:|---:|---:|
| Random Forest | 0.731618 | 0.926532 | 0.685136 |
| XGBoost | 0.740242 | 0.911523 | 0.680962 |
| Gradient Boosting | 0.740924 | 0.910326 | 0.682888 |

These values are canonical reruns for 9726 complete-feature rows. They are not spatial validation results.

### Spatial GroupKFold

| Model | Mean R2 | R2 standard deviation | Mean RMSE | Mean MAE |
|---|---:|---:|---:|---:|
| Random Forest | 0.569120 | 0.118675 | 1.080813 | 0.810574 |
| XGBoost | 0.591889 | 0.116318 | 1.051312 | 0.793883 |
| Gradient Boosting | 0.593304 | 0.127252 | 1.046789 | 0.791548 |

The corrected spatial comparison did not use the legacy target-derived neighbor/lag features.

## Temporal backtest

- Train: 2000-2020
- Holdout: 2025
- Training rows: 8105
- Holdout rows: 1621
- Gradient Boosting R2: 0.495798
- RMSE: 1.070161 C
- MAE: 0.882256 C

## 2030 LST scenario

- Method: Gradient Boosting, 2025 complete-feature baseline, cell-level NDVI/NDBI/night-LST trends, 25 million city-wide population assumption
- 2030 cells: 1621 complete-feature cells
- 2025 observed mean: 26.323037 C
- 2030 model mean: 25.668976 C
- 2030 model range: 19.373492 to 33.240724 C
- Scenario mean change: -0.654061 C
- Holdout RMSE: 1.070161 C

The 2030 result is an extrapolated LST model scenario, not a green-space-area forecast or a locally validated warming projection.

## Exploratory health and economic assessment

The scripts retain an illustrative health/economic component. The 2030 health output is based on 1621 complete-feature grid rows and a uniform 25 million-population allocation. It is not a measured outcome.

The exploratory 2030 economic total is currently $1,632,243 USD/year in the rerun, consisting of $1,632,243 health cost under the existing assumptions and zero model-derived cooling/productivity increments because the mean LST scenario decreases. This is not an observed Dhaka economic loss.
