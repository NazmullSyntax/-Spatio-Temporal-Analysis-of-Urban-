# Manuscript Final Review

## Overall status

The manuscript is academically improved and internally consistent with the
canonical verified outputs. It is **not submission-ready** until the original
satellite, population, boundary, and local health/economic sources listed below
are resolved.

## Numerical QA

- Annual NDVI, NDBI, daytime-LST, and nighttime-LST values match
  `06_final_output/year_descriptive_statistics.csv`.
- Random-split and spatial-fold model values match `FINAL_MODEL_COMPARISON.csv`.
- Temporal backtest values match `06_final_output/2030_scenario_backtest.csv`.
- 2030 model values match `06_final_output/2030_scenario_summary.json`.
- Health and economic totals match the existing corrected output CSV files.
- The 2010 NDVI value remains unchanged and is explicitly unverified.

## Manuscript improvements completed

- Expanded the literature review with verified urban remote-sensing, LST,
  spatial-validation, and heat-health literature.
- Added formulas for reflectance scaling, NDVI, NDBI, nighttime LST, Pearson
  correlation, MAE, RMSE, R², and exploratory health burden.
- Added study-area geography, CRS, grid, clipping, area, and boundary-limit
  discussion.
- Distinguished random validation, spatial validation, and temporal holdout.
- Added 2030 uncertainty and health/economic limitations.
- Added publication-quality figure and table inventory entries.
- Completed DOI verification for the confirmed citation set.

## Remaining issues preventing journal submission

1. Original Landsat Collection 2 GeoTIFFs or GEE task/export logs are missing,
   so the satellite processing cannot be independently reproduced.
2. The 2010 NDVI anomaly cannot be attributed to a scene, season, QA, band,
   scaling, or merge error.
3. No genuine gridded population product is available.
4. The Dhaka district/city/boundary definition is not conclusively documented.
5. Local health surveillance or a Dhaka-specific exposure-response relationship
   is missing.
6. Several economic and health coefficients remain assumptions or have
   incomplete source bibliographic information.
7. The exact 2030 population source is missing.
8. Several historical literature claims in existing thesis chapters remain
   incomplete and are not included as completed citations in the manuscript.

## Recommended next submission steps

1. Obtain original GEE task logs or exported rasters and rerun 2010.
2. Reconcile the project boundary against a named official source.
3. Add a gridded population dataset or remove grid-level population claims.
4. Replace assumed health coefficients with exact peer-reviewed or
   official Dhaka-specific sources.
5. Verify and finalize ILO, IEA, Burkart, Rahman, and local population citations.
6. Regenerate study-area and temporal maps only after source layers are complete.
7. Conduct an external reference and DOI check before final journal formatting.
