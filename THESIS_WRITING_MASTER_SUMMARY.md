# THESIS WRITING MASTER DATA & RESULTS SUMMARY

Consolidated summary of verified datasets, model validation metrics, scenario outputs, and methodological limitations.

## 1. Master Dataset Overview (`01_data/master/dhaka_green_space_master.csv`)
- **Total Rows:** 37,890
- **Unique Grid Cells:** 6,315
- **Study Years:** [2000, 2005, 2010, 2015, 2020, 2025]
- **Complete-case rows (all features valid):** 9,726

### Missing Values Summary:
|  | Missing_Count |
| --- | --- |
| grid_id | 0 |
| Year | 0 |
| NDVI | 120 |
| NDBI | 120 |
| LST | 120 |
| LST_Night | 28164 |
| lon | 0 |
| lat | 0 |
| Population | 0 |
| Density_per_km2 | 0 |

## 2. Annual Descriptive Statistics (2000–2025)
| Year | rows | grid_cells | NDVI_valid | NDVI_missing | NDVI_mean | NDVI_std | NDBI_valid | NDBI_missing | NDBI_mean | NDBI_std | LST_valid | LST_missing | LST_mean | LST_std | LST_Night_valid | LST_Night_missing | LST_Night_mean | LST_Night_std |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2000 | 6315 | 6315 | 6295 | 20 | 0.1598332715267383 | 0.06009606458548928 | 6295 | 20 | -0.056471576532872644 | 0.03656425870530169 | 6295 | 20 | 25.046005170392615 | 1.3804740702952278 | 1621 | 4694 | 14.77826650215919 | 0.9890538654117103 |
| 2005 | 6315 | 6315 | 6295 | 20 | 0.15296108673906403 | 0.06002291485212071 | 6295 | 20 | -0.06508165185568816 | 0.044940264770754905 | 6295 | 20 | 24.59166179651774 | 1.6616234913353456 | 1621 | 4694 | 16.097341664269127 | 1.051286726437126 |
| 2010 | 6315 | 6315 | 6295 | 20 | 0.09967069943712471 | 0.0416773941162716 | 6295 | 20 | -0.0542979907605646 | 0.04360381225977832 | 6295 | 20 | 24.525840313178513 | 1.735402671973001 | 1621 | 4694 | 14.743615937671818 | 1.2627791620990862 |
| 2015 | 6315 | 6315 | 6295 | 20 | 0.17157543457466112 | 0.07265532491781487 | 6295 | 20 | -0.07328458603213797 | 0.051298463368596614 | 6295 | 20 | 25.589730888654667 | 1.7918069083911048 | 1621 | 4694 | 15.640486515434409 | 1.1970863042456081 |
| 2020 | 6315 | 6315 | 6295 | 20 | 0.17567607681183162 | 0.07391298638861463 | 6295 | 20 | -0.07081231991073507 | 0.04881287484535204 | 6295 | 20 | 25.11190293468311 | 2.1045327618775387 | 1621 | 4694 | 14.93493834569379 | 1.2919808718513481 |
| 2025 | 6315 | 6315 | 6295 | 20 | 0.17665085202305428 | 0.07290015376707999 | 6295 | 20 | -0.06646816156543871 | 0.044243421045375056 | 6295 | 20 | 26.28177391857066 | 1.520468240974845 | 1621 | 4694 | 16.716568171041377 | 1.3476898341447878 |

## 3. Correlation & Regression Analysis
### Pearson Correlation (`03_results/tables/correlation_results.csv`):
| Relationship | Pearson_r | P_value | Significant |
| --- | --- | --- | --- |
| NDVI vs LST | -0.08266202492566581 | 3.211763884405001e-16 | YES |
| NDBI vs LST | 0.6127986625938047 | 0.0 | YES |
| NDVI vs LST_Night | -0.4311916265474576 | 0.0 | YES |
| NDBI vs LST_Night | 0.3666251607252266 | 3.5138500337347415e-307 | YES |

### OLS Regression (`03_results/tables/regression_lst.txt`):
```text
                            OLS Regression Results                            
==============================================================================
Dep. Variable:                    LST   R-squared:                       0.522
Model:                            OLS   Adj. R-squared:                  0.522
Method:                 Least Squares   F-statistic:                     5303.
Date:                Sat, 17 Oct 2026   Prob (F-statistic):               0.00
Time:                        02:53:25   Log-Likelihood:                -15958.
No. Observations:                9726   AIC:                         3.192e+04
Df Residuals:                    9723   BIC:                         3.194e+04
Df Model:                           2                                         
Covariance Type:            nonrobust                                         
==============================================================================
                 coef    std err          t      P>|t|      [0.025      0.975]
------------------------------------------------------------------------------
const         25.5257      0.032    805.618      0.000      25.464      25.588
NDVI          13.0039      0.239     54.516      0.000      12.536      13.471
NDBI          36.3686      0.355    102.309      0.000      35.672      37.065
==============================================================================
Omnibus:                       71.016   Durbin-Watson:                   0.716
Prob(Omnibus):                  0.000   Jarque-Bera (JB):               86.649
Skew:                          -0.137   Prob(JB):                     1.53e-19
Kurtosis:                       3.373   Cond. No.                         31.5
==============================================================================

Notes:
[1] Standard Errors assume that the covariance matrix of the errors is correctly specified.
```

## 4. Machine Learning Models Comparison (`06_final_output/FINAL_MODEL_COMPARISON.csv`)
| Model | Dataset_version | Feature_set | Validation_method | Number_of_folds | R2 | RMSE | MAE | Mean_performance | Standard_deviation | Verification_status | Samples |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Random Forest | master_csv_clean_dropna | NDVI\|NDBI\|LST_Night\|Population\|Year | Random 80/20 split | 1 | 0.7316176005144199 | 0.9265321930105027 | 0.6851356928259947 | 0.7316176005144199 |  | VERIFIED_THIS_RUN | 9726 |
| XGBoost | master_csv_clean_dropna | NDVI\|NDBI\|LST_Night\|Population\|Year | Random 80/20 split | 1 | 0.7402421706929718 | 0.9115233984092367 | 0.6809615902452143 | 0.7402421706929718 |  | VERIFIED_THIS_RUN | 9726 |
| Gradient Boosting | master_csv_clean_dropna | NDVI\|NDBI\|LST_Night\|Population\|Year | Random 80/20 split | 1 | 0.7409241596506848 | 0.9103260187917324 | 0.682887631810719 | 0.7409241596506848 |  | VERIFIED_THIS_RUN | 9726 |
| Random Forest | master_csv_clean_dropna | NDVI\|NDBI\|LST_Night\|Population\|Year | 5-fold GroupKFold by latitude bin | 5 | 0.5691196389505032 | 1.0808133232263686 | 0.8105737253573739 | 0.5691196389505032 | 0.1186747765620886 | VERIFIED_THIS_RUN | 9726 |
| XGBoost | master_csv_clean_dropna | NDVI\|NDBI\|LST_Night\|Population\|Year | 5-fold GroupKFold by latitude bin | 5 | 0.5918892095687316 | 1.0513121064648514 | 0.7938834859918223 | 0.5918892095687316 | 0.11631771108181126 | VERIFIED_THIS_RUN | 9726 |
| Gradient Boosting | master_csv_clean_dropna | NDVI\|NDBI\|LST_Night\|Population\|Year | 5-fold GroupKFold by latitude bin | 5 | 0.5933043116064394 | 1.0467888159742125 | 0.7915479965507162 | 0.5933043116064394 | 0.1272517825948653 | VERIFIED_THIS_RUN | 9726 |

## 5. Verified Leak-Free STTN Model Results (`06_final_output/verified_sttn_spatial_metrics.csv`)
*File not found: `06_final_output/verified_sttn_spatial_metrics.csv`*

## 6. 2030 LST Prediction Scenario & Backtest
### 2030 Backtest Metrics (`06_final_output/2030_scenario_backtest.csv`):
| Method | Training_samples | Holdout_samples | Features | R2 | RMSE | MAE | Model |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Train through 2020; hold out 2025 | 8105 | 1621 | NDVI\|NDBI\|LST_Night\|Population\|Year | 0.495797527364894 | 1.0701605245380486 | 0.8822557571703142 | Gradient Boosting |

### 2030 Scenario Summary (`06_final_output/2030_scenario_summary.json`):
```json
{
  "Baseline_year": 2025,
  "Scenario_year": 2030,
  "Cell_count": 1621,
  "2025_observed_mean_LST_C": 26.323036686827624,
  "2030_model_mean_LST_C": 25.66897616076312,
  "2030_model_min_LST_C": 19.3734923562641,
  "2030_model_max_LST_C": 33.24072365518184,
  "Scenario_mean_change_C": -0.6540605260645052,
  "Holdout_RMSE_C": 1.0701605245380486,
  "Illusory_population_note": "25,000,000 is a city-wide 2030 assumption repeated across grid rows.",
  "No_green_space_area_forecast": true
}
```

## 7. Exploratory Health & Economic Burden Tables
### Health Burden (`03_results/tables/health_burden.csv`):
| Year | Exposed_Pop | Heat_Deaths | Heat_Hospitalizations | Heat_ED_Visits |
| --- | --- | --- | --- | --- |
| 2025 | 277606.4157927204 | 14.00274865074772 | 139.41534720191873 | 567.4556176966104 |
| 2030 | 308451.57310302265 | 15.689515037939692 | 155.56046846545414 | 643.5967844849007 |

### Economic Burden 2030 (`03_results/tables/economic_burden_2030.csv`):
| Category | Cost_USD |
| --- | --- |
| Cooling Electricity | 0.0 |
| Productivity Loss | 0.0 |
| Health Burden | 1632243.436711305 |
| Total | 1632243.436711305 |

## 8. Important Audit Corrections & Limitations (`06_final_output/correction_summary.json`)
```json
{
  "dataset_rows": 37890,
  "unique_grid_cells": 6315,
  "years": [
    2000,
    2005,
    2010,
    2015,
    2020,
    2025
  ],
  "duplicate_year_grid_rows": 0,
  "grid_crs": "EPSG:32646",
  "grid_clipped_area_km2": 1477.7683614242856,
  "grid_min_area_km2": 3.029590769326762e-06,
  "grid_max_area_km2": 0.25,
  "population_gridded": false,
  "population_source": "City-wide annual table; repeated across grid rows",
  "ndvi_2010_status": "NOT VERIFIABLE - original raster/scene metadata absent"
}
```

## 9. Existing Draft Reference (`FINAL_RESEARCH_PAPER.md` - First 3000 chars)
# Spatiotemporal Assessment of Urban Green Space and Land Surface Temperature Dynamics in Dhaka, Bangladesh (2000-2025): A Spatial Machine Learning-Based Scenario Analysis for 2030

## Abstract

Rapid urbanization in Dhaka has raised concerns about green-space loss, built-up expansion, and increasing urban heat exposure. This study evaluates 2000-2025 environmental dynamics using a 6,315-cell spatial grid, satellite-derived NDVI and NDBI, daytime Land Surface Temperature (LST), and nighttime MODIS LST where available. The available master dataset contains 37,890 grid-year observations. Mean NDVI increased from 0.159833 in 2000 to 0.176651 in 2025, while 2010 showed an anomalously low mean of 0.099671 that could not be independently verified because original rasters and scene metadata were unavailable. Mean daytime LST was 25.0460 C in 2000 and 26.2818 C in 2025. A random 80/20 split was reconciled separately from spatial validation: Gradient Boosting achieved R2 0.740924 under random evaluation, compared with 0.593304 mean R2 under five-fold latitude-bin GroupKFold. A temporal holdout trained through 2020 and held out 2025 produced R2 0.495798 and RMSE 1.070161 C for the available complete-feature subset. The 2030 LST scenario produced a mean of 25.668976 C across 1621 complete-feature cells, rather than a validated green-space forecast. The project also retains an exploratory health and economic assessment, clearly identified as assumption-based and not as observed Dhaka mortality or economic loss. The study contributes a transparent correction of spatial and temporal validation practices and demonstrates where satellite evidence supports conclusions and where original data remain necessary.

**Keywords:** urban green space, NDVI, NDBI, land surface temperature, Dhaka, spatial validation, machine learning, 2030 scenario

## 1. Introduction

Dhaka, Bangladesh, has undergone rapid population growth and urban expansion. Dense built-up environments can reduce vegetation cover and alter surface energy balance, while urban heat has implications for environmental quality, public health, and economic activity. Remote sensing provides repeated, spatially explicit observations of vegetation and surface temperature. However, NDVI, NDBI, and satellite-derived LST are not interchangeable with field-measured vegetation, air temperature, or human exposure.

This project investigates urban environmental change from 2000 to 2025 and constructs a 2030 LST scenario where the existing data support extrapolation. The research addresses green-space dynamics, built-up patterns, daytime and nighttime LST, relationships among variables, spatial machine-learning validation, and exploratory socioeconomic implications.

### 1.1 Research objectives

1. Describe NDVI and NDBI change in Dhaka.
2. Analyze daytime and nighttime LST patterns.
3. Evaluate associations between vegetation, built-up patterns, and LST.
4. Reconcile random and spatial model validation.
5. Examine the 
... [Truncated]
