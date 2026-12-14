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
5. Examine the feasibility of a 2030 LST scenario.
6. Preserve an exploratory, assumption-based health and economic interpretation.

### 1.2 Research questions

1. How did observed NDVI, NDBI, and LST vary between 2000 and 2025?
2. What relationships exist among vegetation, built-up cover, and LST?
3. How does spatial validation change apparent model performance?
4. What 2030 LST scenario is supported by the existing complete-feature data?
5. What potential health and socioeconomic consequences merit planning attention?

## 2. Literature review

### 2.1 Urban green space and remote-sensing monitoring

Rapid population growth, transport expansion, and infill development can convert agricultural land, wetlands, and urban vegetation to impervious surfaces. Remote sensing is commonly used to quantify such change because it provides repeatable, spatially extensive observations across multiple decades. Landsat imagery has therefore become central to long-term urban land-cover and land-surface monitoring (Wulder et al., 2016). Google Earth Engine additionally provides a scalable environment for archive processing and analysis (Gorelick et al., 2017).

In Dhaka, Dewan and Yamaguchi (2009) demonstrated substantial land-use and land-cover change in Greater Dhaka using Landsat imagery, illustrating the value of long-term remote sensing for urbanization research. Their work supports the relevance of repeated vegetation and built-up assessment, although its spatial boundary, time points, and exact change metrics should not be assumed to match the present study without source-level comparison.

### 2.2 Vegetation and built-up indices

The Normalized Difference Vegetation Index (NDVI) combines near-infrared and red reflectance to represent vegetation density and vigor (Tucker, 1979). It is widely used for urban vegetation assessment, but mixed pixels, seasonality, shadows, soil exposure, and sensor differences can affect interpretation. Weng, Lu, and Schubring (2004) showed that vegetation abundance is strongly relevant to urban thermal patterns, while also demonstrating that index-based relationships vary with land-cover composition and spatial scale.

The Normalized Difference Built-up Index (NDBI) identifies impervious built-up surfaces using shortwave-infrared and near-infrared reflectance (Zha et al., 2003). NDBI should be interpreted as a spectral built-up indicator rather than direct land-cover classification. Its value depends on class separability, atmospheric correction, water bodies, bare soil, and seasonal conditions.

### 2.3 Land surface temperature and urban heat

Land Surface Temperature (LST) represents the radiometric temperature of land surfaces, including roofs, roads, bare soil, and vegetation. It is distinct from near-surface air temperature and from individual heat exposure (Voogt and Oke, 2003). Consequently, a difference in satellite-derived LST does not directly quantify a difference in human air-temperature exposure or heat-related morbidity.

Imhoff et al. (2010) found that satellite-derived urban heat-island intensity varies across biomes and climate regions, underscoring the need for regional interpretation. Weng, Lu, and Schubring (2004) linked vegetation abundance and thermal patterns, but correlations are not evidence that vegetation alone causes observed LST differences. Surface composition, urban geometry, weather, moisture, sensor timing, and local energy use can also influence LST.

### 2.4 Spatial machine learning and validation

Random Forest, Gradient Boosting, and XGBoost can model nonlinear relationships among environmental features. These algorithms remain sensitive to validation design, feature construction, and spatial or temporal autocorrelation. Roberts et al. (2017) emphasize that conventional cross-validation can underestimate prediction error when observations are spatially, temporally, or hierarchically structured. Spatially blocked or grouped validation should therefore be interpreted as a more conservative generalization test.

The row-shift neighbor feature used in some existing scripts is not a validated geographic-neighbor feature. A target-derived neighbor must be constructed only from training observations within each fold; otherwise target values from validation cells can enter the validation feature set. This distinction is fundamental to the present corrected model comparison.

### 2.5 Heat, health, and economic impacts

Epidemiological evidence shows that ambient heat can contribute to premature mortality and morbidity, but the relationship is nonlinear and depends on acclimatization, thresholds, population vulnerability, infrastructure, and the temperature metric (Gasparrini et al., 2015). For Dhaka, the project does not have local surveillance data or a locally validated exposure-response model. Therefore, LST should not be translated directly into Dhaka mortality or hospitalization estimates.

Heat can also affect labor productivity, cooling demand, health-service use, and household or infrastructure costs. The International Energy Agency (2018) documents increasing global cooling electricity demand, but it does not provide a locally validated Dhaka electricity elasticity. Similarly, heat-productivity and economic coefficients vary by sector and working conditions and require local evidence before they can be presented as measured Dhaka losses.

## 3. Study area and methodology

### 3.1 Study area

Dhaka is located in central Bangladesh in the low-lying Ganges-Brahmaputra-Meghna
delta system. Its urban environment is characterized by dense development,
peri-urban expansion, land reclamation, water bodies, and fragmented vegetation.
The project boundary is the local Dhaka boundary or district boundary supplied
with the repository. It is not a newly inferred administrative boundary.

### Table 1. Spatial and data characteristics

| Item | Project evidence |
|---|---|
| Grid | 500 m target grid clipped to the project Dhaka boundary |
| Grid records | 6315 |
| Grid CRS | EPSG:32646 |
| Projected clipped area | 1477.768 km² |
| Years | 2000, 2005, 2010, 2015, 2020, 2025 |
| NDVI/NDBI/daytime-LST valid observations per year | 6295 |
| Nighttime-LST valid observations per year | 1621 |
| Population source | Local city-wide annual table |

The project uses Dhaka district/boundary inputs and a 500 m grid. The processed grid contains 6315 records in EPSG:32646 and 1477.768 km2 of projected clipped area. Individual clipped cells vary in area; edge and boundary cells are not full 500 m squares.

The available boundary provenance does not establish a unique Dhaka City Corporation versus Dhaka District definition. Thus, the paper describes the study area according to the project boundary and does not claim an independent administrative-boundary validation.

### 3.2 Satellite data

The GEE scripts use Landsat products and MODIS MOD11A1 nighttime LST. A corrected script is provided for Landsat Collection 2:

- Surface reflectance scaling: DN x 0.0000275 - 0.2
- Surface temperature scaling: DN x 0.00341802 + 149.0, then -273.15 for Celsius
- QA_PIXEL fill, dilated cloud, cloud, cloud-shadow, and snow masking
- December-February season

The corrected script was not executed in GEE because original task credentials and execution metadata were not available.

#### Satellite data characteristics

| Data | Sensor or product | Purpose | Native scale |
|---|---|---|---|
| Landsat 5 | Thematic Mapper Collection 2 Level-2 | NDVI, NDBI, daytime LST for 2000-2010 in the project workflow | 30 m optical; 30 m exported LST |
| Landsat 7 | Enhanced Thematic Mapper Plus Collection 2 Level-2 | Daytime environmental indices where used | 30 m optical |
| Landsat 8/9 | OLI/TIRS Collection 2 Level-2 | NDVI, NDBI, daytime LST for later years | 30 m optical; 30 m exported LST |
| MODIS MOD11A1 | MODIS/061/MOD11A1 | Nighttime LST | 1 km |

The repository does not include the original GeoTIFFs or GEE task logs.
Accordingly, the original acquisition date, scene count, cloud mask, and export
execution cannot be independently reproduced from this manuscript alone.

#### Collection 2 scaling and quality control

For an input digital number (DN), the corrected surface-reflectance transformation is:

\[
SR = DN \times 0.0000275 - 0.2
\]

The corrected surface-temperature transformation is separate:

\[
T_K = DN \times 0.00341802 + 149.0
\]

\[
T_C = T_K - 273.15
\]

The reflectance scale is not applied to the thermal band. A Collection 2
pixel-quality mask should exclude QA_PIXEL fill, dilated cloud, cloud,
cloud-shadow, snow, and invalid thermal observations where present.

### 3.3 Indices

For Landsat 5/7, NDVI uses near-infrared and red bands; for Landsat 8/9, it uses
SR_B5 and SR_B4. NDBI uses the shortwave-infrared and near-infrared pair
appropriate to the sensor.

\[
NDVI = \frac{NIR-Red}{NIR+Red}
\]

\[
NDBI = \frac{SWIR-NIR}{SWIR+NIR}
\]

Nighttime MODIS LST is scaled with:

\[
LST_{night,C} = DN \times 0.02 - 273.15
\]

It is retained as nighttime LST in the grid dataset, but only 1621 grid records
per year contain a value.

### 3.4 Grid and population

The population table provides 10.5 million in 2000, 12.5 million in 2005, 14.5 million in 2010, 17.5 million in 2015, 21 million in 2020, and 23 million in 2025. These values are city-wide and were repeated into every grid row. They are not gridded population estimates.

The grid is 500 m by 500 m before clipping. Clipping changes the geometry and
area of boundary cells. The shapefile CRS is EPSG:32646, and individual clipped
areas must therefore be calculated in this projected CRS rather than from
unweighted 500 m assumptions. The calculated projected clipped-grid area is
1477.768 km². The project boundary provenance and the distinction between Dhaka
District and Dhaka City Corporation or other administrative definitions require
original source metadata before a more precise boundary interpretation can be made.

### 3.5 Statistical and machine-learning analysis

Annual means, standard deviations, and valid/missing counts were calculated
from the master CSV. Pearson correlation was used for descriptive association:

\[
r=\frac{\sum_{i=1}^{n}(x_i-\bar{x})(y_i-\bar{y})}
{\sqrt{\sum_{i=1}^{n}(x_i-\bar{x})^2}\sqrt{\sum_{i=1}^{n}(y_i-\bar{y})^2}}
\]

The Pearson coefficient describes linear association and does not establish
causation.

Random-split models used 9726 complete-feature observations and an 80/20
train-test separation. Random Forest uses an ensemble of decision trees,
XGBoost uses boosted additive trees, and Gradient Boosting uses sequential
error correction through regression trees.

Spatial validation used five `GroupKFold` folds grouped by latitude bins.
Preprocessing and model fitting were performed without legacy target-neighbor
features. This is spatial separation by the available latitude grouping, not
proof of spatial independence across every grid neighborhood.

The 2030 scenario used the 2025 complete-feature baseline, per-grid 2000-2025 trends for NDVI, NDBI, and nighttime LST where observed, and a 25 million city-wide 2030 population assumption. It did not add a separate empirical LST trend after model prediction.

### 3.6 Temporal backtesting

The temporal holdout trains the Gradient Boosting model through 2020 and predicts 2025. It is a backward temporal test, not a complete 2030 forecast validation.

Model performance was summarized using:

\[
MAE=\frac{1}{n}\sum_{i=1}^{n}|y_i-\hat y_i|
\]

\[
RMSE=\sqrt{\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2}
\]

\[
R^2=1-\frac{\sum_i(y_i-\hat y_i)^2}{\sum_i(y_i-\bar y)^2}
\]

### 3.7 Exploratory health and economic assessment

The health/economic output uses an illustrative 30 C threshold, assumed coefficients, baseline rates, uniform population allocation, and economic unit costs. It is retained only as a scenario. LST is not treated as direct human exposure.

For grid cell \(i\), the exploratory health script uses:

\[
B_{i,k}=Pop_i \times Rate_k \times
\left(1+C_k\left(LST_i-T\right)\right)
\]

where \(T\) is 30 C, \(B_{i,k}\) is an illustrative burden for outcome
\(k\), \(Pop_i\) is the uniformly allocated population, \(Rate_k\) is an assumed
baseline rate, and \(C_k\) is an assumed percentage increase per degree above
the threshold. The 2%, 1%, and 5% coefficients are project assumptions or
literature-transfer claims and are not locally validated Dhaka coefficients.
The 5% ED-visit coefficient is not attributed to WHO in this manuscript.

"The health and economic impact assessment is presented as an exploratory scenario analysis to illustrate the potential consequences of increasing urban heat exposure. The estimates are based on published literature, available secondary data, and explicitly stated assumptions. They are not intended to represent observed or locally validated mortality, hospitalization, or economic-loss statistics for Dhaka."

## 4. Results

### Table 2. Annual descriptive statistics

| Year | NDVI mean | NDVI valid n | NDVI missing n | NDBI mean | Daytime LST mean (C) | Daytime LST valid n | Nighttime LST mean (C) | Nighttime LST valid n |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2000 | 0.159833 | 6295 | 20 | -0.056472 | 25.046005 | 6295 | 14.778267 | 1621 |
| 2005 | 0.152961 | 6295 | 20 | -0.065082 | 24.591662 | 6295 | 16.097342 | 1621 |
| 2010 | 0.099671 | 6295 | 20 | -0.054298 | 24.525840 | 6295 | 14.743616 | 1621 |
| 2015 | 0.171575 | 6295 | 20 | -0.073285 | 25.589731 | 6295 | 15.640487 | 1621 |
| 2020 | 0.175676 | 6295 | 20 | -0.070812 | 25.111903 | 6295 | 14.934938 | 1621 |
| 2025 | 0.176651 | 6295 | 20 | -0.066468 | 26.281774 | 6295 | 16.716568 | 1621 |

Source: `06_final_output/year_descriptive_statistics.csv`. Values are the available
project master-data observations.

### 4.1 NDVI

Observed mean NDVI was 0.159833 in 2000, 0.152961 in 2005, 0.099671 in 2010, 0.171575 in 2015, 0.175676 in 2020, and 0.176651 in 2025. The 2010 mean is a clear anomaly but remains unverified pending original source rasters and scene metadata.

### 4.2 NDBI

Mean NDBI was -0.056472 in 2000, -0.065082 in 2005, -0.054298 in 2010, -0.073285 in 2015, -0.070812 in 2020, and -0.066468 in 2025.

### 4.3 Daytime LST

Mean daytime LST was 25.0460 C in 2000, 24.5917 C in 2005, 24.5258 C in 2010, 25.5897 C in 2015, 25.1119 C in 2020, and 26.2818 C in 2025.

### 4.4 Nighttime LST

Nighttime LST coverage is sparse. It has 1621 observations in each year in the master data and should not be assumed to cover all 6315 grid cells.

### 4.5 Machine-learning comparison

### Table 3. Reconciled model comparison

| Validation | Model | R² | RMSE (C) | MAE (C) | Mean R² standard deviation |
|---|---|---:|---:|---:|---:|
| Random 80/20 | Random Forest | 0.731618 | 0.926532 | 0.685136 | Not applicable |
| Random 80/20 | XGBoost | 0.740242 | 0.911523 | 0.680962 | Not applicable |
| Random 80/20 | Gradient Boosting | 0.740924 | 0.910326 | 0.682888 | Not applicable |
| 5-fold latitude GroupKFold | Random Forest | 0.569120 | 1.080813 | 0.810574 | 0.118675 |
| 5-fold latitude GroupKFold | XGBoost | 0.591889 | 1.051312 | 0.793883 | 0.116318 |
| 5-fold latitude GroupKFold | Gradient Boosting | 0.593304 | 1.046789 | 0.791548 | 0.127252 |

Source: `FINAL_MODEL_COMPARISON.csv`. Random-split and spatial-fold estimates
must not be presented as equivalent validation protocols.

Under random 80/20 evaluation, Random Forest achieved R2 0.731618, RMSE 0.926532, and MAE 0.685136 C. XGBoost achieved R2 0.740242, RMSE 0.911523, and MAE 0.680962 C. Gradient Boosting achieved R2 0.740924, RMSE 0.910326, and MAE 0.682888 C.

Under five-fold latitude-bin GroupKFold, mean R2 was 0.569120 for Random Forest, 0.591889 for XGBoost, and 0.593304 for Gradient Boosting. RMSE and MAE also increased or varied relative to random evaluation. These results should not be presented as identical validation protocols.

### 4.6 Temporal backtest

### Table 4. Temporal 2025 holdout

| Item | Value |
|---|---:|
| Training period | 2000-2020 |
| Holdout period | 2025 |
| Training samples | 8105 |
| Holdout samples | 1621 |
| Model | Gradient Boosting |
| R² | 0.495798 |
| RMSE (C) | 1.070161 |
| MAE (C) | 0.882256 |

Source: `06_final_output/2030_scenario_backtest.csv`.

Training through 2020 and holding out 2025 produced R2 0.495798, RMSE 1.070161 C, and MAE 0.882256 C for the complete-feature holdout subset.

### 4.7 2030 LST scenario

### Table 5. 2030 LST scenario

| Measure | Value |
|---|---:|
| Scenario year | 2030 |
| Grid rows | 1621 |
| 2025 observed mean LST (C) | 26.323037 |
| 2030 model mean LST (C) | 25.668976 |
| 2030 model minimum (C) | 19.373492 |
| 2030 model maximum (C) | 33.240724 |
| Scenario mean change (C) | -0.654061 |
| Holdout RMSE reference (C) | 1.070161 |

Source: `06_final_output/2030_scenario_summary.json`. The result predicts LST,
not a green-space area, mortality count, or direct health outcome.

The corrected 2030 scenario included 1621 complete-feature grid rows. The 2025 observed mean was 26.323037 C and the 2030 model mean was 25.668976 C, with a scenario mean change of -0.654061 C. The 2030 minimum and maximum were 19.373492 C and 33.240724 C. The temporal holdout RMSE was 1.070161 C.

This scenario does not demonstrate a validated decrease or increase in green-space area.

### 4.8 Exploratory health and economic implications

### Table 6. Exploratory health scenario

| Year | Uniformly allocated population | Heat-exposed population | Indicative heat deaths | Indicative hospitalizations | Indicative ED visits |
|---|---:|---:|---:|---:|---:|
| 2025 | 25,000,000 | 277606.416 | 14.003 | 139.415 | 567.456 |
| 2030 | 25,000,000 | 308451.573 | 15.690 | 155.560 | 643.597 |

Source: `03_results/tables/health_burden.csv`. These are assumption-based
scenario estimates, not observed outcomes. The population is allocated equally
across available grid rows and is not gridded population data.

### Table 7. Exploratory economic scenario

| Category | Indicative cost (USD/year) |
|---|---:|
| Cooling electricity | 0 |
| Productivity loss | 0 |
| Health burden | 1632243.437 |
| Total | 1632243.437 |

Source: `03_results/tables/economic_burden_2030.csv`. The zero cooling and
productivity values follow the corrected mean-decrease LST scenario and do not
constitute a validated benefit estimate.

### 4.9 Figure inventory

The following figures are directly supported by the corrected project outputs:

1. [2010 NDVI anomaly chart](06_final_output/ndvi_2010_anomaly.png).
2. [2025 versus 2030 corrected LST distribution](06_final_output/lst_2025_vs_2030_corrected.png).
3. [Health exposure map](03_results/maps/health_exposure_maps.png), retained only
   as an exploratory illustration.
4. [Study area boundary and 500 m grid](06_final_output/publication_figures/publication_study_area_grid.png).
5. [Publication NDVI trend](06_final_output/publication_figures/publication_ndvi_trend.png).
6. [Publication NDBI trend](06_final_output/publication_figures/publication_ndbi_trend.png).
7. [Publication daytime LST trend](06_final_output/publication_figures/publication_daytime_lst_trend.png).
8. [Random versus spatial model R²](06_final_output/publication_figures/publication_model_validation.png).
9. [Exploratory economic scenario](06_final_output/publication_figures/publication_exploratory_economic.png).

The final manuscript does not present original satellite rasters or unsupplied
study-area/NDVI/NDBI map panels as independently reproduced results.

The 2030 health output used an illustrative uniform population denominator and heat coefficient. The model values are not observed mortality, hospitalization, or ED-visit statistics. The economic rerun retained an illustrative $1,632,243 USD/year health-cost component, with zero additional cooling electricity and worker-productivity terms under a mean-decrease LST scenario. These outputs do not represent measured Dhaka losses.

## 5. Discussion

### 5.1 Temporal vegetation and built-up patterns

The annual NDVI pattern does not represent a monotonic decline. The mean value
is lower in 2005 than 2000, rises sharply after 2010, and remains relatively
stable in 2020 and 2025. This pattern should not be interpreted as a continuous
greening trend without investigation of seasonal consistency and sensor changes.
In particular, 2010 remains lower than every later year and lower than 2005.
The 20 missing NDVI values per year are insufficient to explain the full
2010 difference, but missing-raster and scene-level evidence is needed before
processing error can be ruled out or confirmed.

NDBI also does not show a simple linear built-up expansion trend. It becomes
more negative between 2000 and 2015, rises in 2020 and 2025, but remains below
its 2015 minimum. Because NDBI is a spectral index, these results indicate
relative built-up-surface patterns rather than measured impervious-area change.
The 2010 NDVI and NDBI anomalies should be assessed jointly with acquisition
season, sensor, QA masking, and composite method.

### 5.2 Land surface temperature

The mean daytime LST fluctuates from 24.5917 C in 2005 to 26.2818 C in 2025.
The 1.2358 C difference between 2000 and 2025 is a descriptive period difference,
not an estimate of a linear annual warming trend or a causal urban heat effect.
Nighttime LST is sparse and varies by year, with 1621 valid grid records rather
than complete coverage of 6315 cells. It should not be presented as an
all-grid nighttime temperature map.

The NDVI and LST patterns indicate associations but do not establish causality.
The 2010 NDVI anomaly deserves further examination with source imagery and
metadata. It cannot responsibly be attributed to cloud masking or reflectance
scaling without rerunning the original scenes.

### 5.3 Validation and model interpretation

The strong difference between random-split and spatial-validation performance
demonstrates that random holdout performance is not evidence of spatial
generalization. Under latitude-binned GroupKFold, the mean R² of Gradient
Boosting declines from 0.740924 to 0.593304. The decline is important despite
the absence of a direct confidence interval for every population-level difference:
it shows that spatially less similar cells are harder to predict than a random
80/20 partition.

The legacy shift-based neighbor features should not be represented as geographic
neighbors. The corrected comparison avoids their target-derived leakage. It does
not, however, prove that all preprocessing or temporal dependencies are eliminated
from every proposed architecture.

### 5.4 2030 scenario and uncertainty

The 2030 result is sensitive to feature extrapolation, sparse nighttime-LST
coverage, city-wide population assumptions, and cell-level trend construction.
The mean decrease of 0.654061 C should not be described as a validated cooling
trend. The model has moderate temporal holdout performance (R² 0.495798) and
RMSE 1.070161 C. The 2030 range also includes values outside the observed
2025 context, illustrating extrapolation risk.

No 2030 green-space area or NDVI forecast is verified. The present result is
limited to an LST model scenario for 1621 complete-feature grid rows.

### 5.5 Health and economic implications

Health and economic outputs illustrate why urban heat can create planning
concerns. Potential exposure, vulnerable populations, cooling demand, outdoor
work, and health-system capacity require more localized evidence. LST cannot be
directly converted to individual exposure or outcome burden without a
scientifically supported exposure relationship.

The 2% mortality, 1% hospitalization, and 5% ED-visit parameters in the project
scripts are not verified Dhaka coefficients in this study. The 5% ED-visit
parameter must not be attributed to the WHO merely because the WHO appears in
the script comments. Baseline rates, population allocation, tariff, wage, and
cost values are also assumption-based. The resulting health and economic values
are indicative scenario estimates, not observed Dhaka outcomes.

## 6. Conclusion

This audit-based correction retains the existing project objectives while improving scientific transparency. It establishes that the 2010 NDVI anomaly remains unresolved, random model performance is not spatial performance, city-wide population is not gridded population, and the 2030 result is an LST scenario rather than a green-space forecast.

The strongest evidence is in annual NDVI, NDBI, and LST tabulation and in leakage-aware model reporting. Satellite rasters, scene metadata, boundary provenance, gridded population, local health surveillance, and validated economic coefficients remain necessary for journal-ready publication.

### Planning implications

- Prioritize urban vegetation and shade in heat-exposed areas.
- Maintain consistent image seasons and QA processes.
- Use gridded population and air-temperature exposure where available.
- Validate health and economic assumptions with Dhaka-specific data.
- Preserve spatially separate and temporally ordered validation.

## References

1. Dewan, A.M., and Yamaguchi, Y. (2009). Land use and land cover change in Greater Dhaka, Bangladesh: Using remote sensing to promote sustainable urbanization. *Applied Geography*, 29(3), 390-401. https://doi.org/10.1016/j.apgeog.2008.12.005
2. Gasparrini, A., Guo, Y., Hashizume, M., et al. (2015). Mortality risk attributable to high and low ambient temperature: a multicountry observational study. *The Lancet*, 386(9991), 369-375. https://doi.org/10.1016/S0140-6736(14)62114-0
3. Gorelick, N., Hancher, M., Dixon, M., Ilyushchenko, S., Thau, D., and Moore, R. (2017). Google Earth Engine: Planetary-scale geospatial analysis for everyone. *Remote Sensing of Environment*, 202, 18-27. https://doi.org/10.1016/j.rse.2017.06.031
4. Imhoff, M.L., Zhang, P., Wolfe, R.E., and Bounoua, L. (2010). Remote sensing of the urban heat island effect across biomes in the continental USA. *Remote Sensing of Environment*, 114(3), 504-513. https://doi.org/10.1016/j.rse.2009.10.008
5. International Energy Agency. (2018). *The Future of Cooling: Opportunities for energy-efficient air conditioning*. https://www.iea.org/reports/the-future-of-cooling
6. Roberts, D.R., Bahn, V., Ciuti, S., et al. (2017). Cross-validation strategies for data with temporal, spatial, hierarchical or phylogenetic structure. *Ecography*, 40(8), 913-929. https://doi.org/10.1111/ecog.02881
7. Tucker, C.J. (1979). Red and photographic infrared linear combinations for monitoring vegetation. *Remote Sensing of Environment*, 8(2), 127-150. https://doi.org/10.1016/0034-4257(79)90013-0
8. Voogt, J.A., and Oke, T.R. (2003). Thermal remote sensing of urban climates. *Remote Sensing of Environment*, 86(3), 370-384. https://doi.org/10.1016/S0034-4257(03)00079-8
9. Weng, Q., Lu, D., and Schubring, J. (2004). Estimation of land surface temperature-vegetation abundance relationship for urban heat island studies. *Remote Sensing of Environment*, 89(3), 467-483. https://doi.org/10.1016/j.rse.2003.11.005
10. World Health Organization. (2023). Climate change and health. https://www.who.int/news-room/fact-sheets/detail/climate-change-and-health
11. Wulder, M.A., White, J.C., Loveland, T.R., et al. (2016). The global Landsat archive: Status, consolidation, and direction. *Remote Sensing of Environment*, 185, 271-283. https://doi.org/10.1016/j.rse.2015.11.032
12. Zha, Y., Gao, J., and Ni, S. (2003). Use of normalized difference built-up index in automatically mapping urban areas from TM imagery. *International Journal of Remote Sensing*, 24(3), 583-594. https://doi.org/10.1080/01431160304987
13. Google Earth Engine. Landsat Collection 1 to Collection 2 migration. https://developers.google.com/earth-engine/landsat_c1_to_c2
14. U.S. Geological Survey. (n.d.). How do I use a scale factor with Landsat Level-2 science products. https://www.usgs.gov/faqs/how-do-i-use-scale-factor-landsat-level-2-science-products
15. U.S. Geological Survey. (n.d.). Landsat Collection 2 Level-2 Science Products. https://www.usgs.gov/landsat-missions/landsat-collection-2-level-2-science-products

## Supplementary materials

- `DATA_SOURCE_AND_REFERENCE_AUDIT.md`
- `HEALTH_ECONOMIC_ASSUMPTIONS.md`
- `FINAL_MODEL_COMPARISON.csv`
- `06_final_output/`
- `02_code/gee/04_collection2_corrected.js`
- `02_code/python/19_generate_corrections.py`
- `02_code/python/20_reconcile_models.py`
- `02_code/python/21_corrected_2030_scenario.py`
