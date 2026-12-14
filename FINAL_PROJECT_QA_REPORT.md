# Final Project QA Report

## QA statuses

### FIXED
- Added explicit 2010 anomaly investigation output without altering 2010 observations.
- Added a corrected Collection 2 GEE export script with reflectance scaling, thermal scaling, and QA_PIXEL masking.
- Reproduced canonical random-split model metrics.
- Reproduced latitude-bin spatial model metrics without legacy row-shift features.
- Calculated actual projected clipped grid areas.
- Documented repeated city-wide population values.
- Added temporal 2025 holdout and 2030 scenario output.
- Added exploratory disclaimers to health/economic scripts.
- Added source and health/economic assumption audits.
- Ran and saved canonical random/spatial model reruns.
- Ran and saved temporal 2025 holdout and 2030 LST scenario.
- Preserved health/economic outputs with exploratory disclaimers.
- Expanded and formatted the final manuscript literature review, study-area,
  methodology, results, and discussion sections.
- Added publication figures from verified annual statistics, model comparison,
  2030 output, economic output, and existing boundary/grid shapefiles.
- Created `MANUSCRIPT_FINAL_REVIEW.md` and `INCOMPLETE_REFERENCES.md`.

### VERIFIED
- 37,890 rows and 6315 unique grid cells.
- No duplicate `(grid_id, Year)` rows.
- Grid CRS EPSG:32646 and total projected clipped area 1477.768 km2.
- Random model rerun reproduces existing saved random-split values.
- Temporal holdout result R2 0.495798 and RMSE 1.070161 C.
- 2030 corrected scenario is 1621 complete-feature rows.

### PARTIALLY VERIFIED
- GEE script correctness: official formula verified, but original export execution is absent.
- Existing figures: consistent where reproducible from master data, but some legacy maps need relabeling.
- Literature references: names are present, but exact bibliographic and coefficient support is incomplete.

### NOT VERIFIABLE
- Whether 2010 NDVI anomaly arose from scene, season, QA, band, scaling, or export error.
- Whether original GEE scripts generated the exact saved master CSV values.
- Exact source provenance for the population table.
- Dhaka-specific health coefficients and baseline rates.
- Locally validated economic coefficients.

### REQUIRES ORIGINAL DATA
- Original Landsat GeoTIFF exports or GEE task logs.
- Scene/acquisition-date and cloud-valid-pixel counts.
- Gridded population dataset.
- Local Dhaka health surveillance and treatment-cost data.

### NOT FIXED
- 2010 NDVI has not been corrected because doing so would be fabricated.
- No green-space 2030 forecast was invented.
- No original raster or gridded population results were fabricated.

## Tests performed

- Automated final numerical cross-check across annual statistics, model comparison, temporal holdout, 2030 summary, health table, and economic table: PASS.
- Python syntax compilation for corrected 2030, health, and economic scripts.
- Data shape, duplicate, missing-value, and year-statistics checks.
- Grid shapefile CRS and area calculation.
- Random-split and latitude-bin spatial reruns.
- 2025 temporal holdout rerun.
- Health/economic scenario reruns.

## Remaining errors or limitations

- The script process may encode degree symbols as replacement characters in Windows legacy console encoding; values remain present in CSV and JSON.
- The five-seed STTN experiment was stopped after prolonged runtime; no STTN fold/seed metrics are claimed in the final results.
- Legacy 2030 and model figures remain in `03_results/`; they should not be mixed with corrected outputs without labels.
- The manuscript is academically improved but remains not submission-ready until
  original rasters/GEE logs, gridded population, boundary provenance, local
  health data, and incomplete references are resolved.
