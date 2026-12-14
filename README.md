# Spatiotemporal Assessment of Urban Green Space and Land Surface Temperature Dynamics in Dhaka, Bangladesh (2000-2025)

## Research overview

This project evaluates observed NDVI, NDBI, daytime and nighttime land surface temperature (LST), spatial machine-learning validation, a 2030 LST scenario, and exploratory health/economic implications for Dhaka.

The corrected analysis is in `06_final_output/`. Original project files and previous outputs are retained and were backed up before correction work.

## Project structure

- `01_data/`: boundaries, population table, grid, and master data
- `02_code/gee/`: Google Earth Engine export scripts
- `02_code/python/`: processing, analysis, modelling, and scenario scripts
- `03_results/`: original and newly regenerated project outputs
- `04_thesis/`: existing thesis chapter drafts
- `06_final_output/`: canonical correction and final-result products
- `PROJECT_AUDIT_REPORT.md`: workspace and scientific audit
- `DATA_SOURCE_AND_REFERENCE_AUDIT.md`: source and reference audit
- `HEALTH_ECONOMIC_ASSUMPTIONS.md`: health/economic assumptions and limitations
- `FINAL_RESEARCH_PAPER.md`: draft research paper
- `FINAL_RESEARCH_RESULTS.md`: canonical verified result summary
- `FIGURE_TABLE_INVENTORY.md`: manuscript figure and table availability
- `FINAL_PROJECT_QA_REPORT.md`: numerical, scientific, and reproducibility QA
- `MANUSCRIPT_FINAL_REVIEW.md`: remaining journal-submission barriers
- `INCOMPLETE_REFERENCES.md`: references and sources not fully verified

## Data sources

- Landsat Collection 2 Level-2 products:
  - https://www.usgs.gov/faqs/how-do-i-use-scale-factor-landsat-level-2-science-products
  - https://www.usgs.gov/landsat-missions/landsat-collection-2-level-2-science-products
- Google Earth Engine Landsat migration:
  - https://developers.google.com/earth-engine/landsat_c1_to_c2
- MODIS nighttime LST: `MODIS/061/MOD11A1`
- Population: local `01_data/raw/socioeconomic/dhaka_population.csv`

The satellite result rasters and GEE task metadata were not included in the repository, so direct raster reproduction is not possible.

The population table is city-wide and annual. It is repeated for every grid row in the master data and must not be interpreted as a gridded population surface.

## Environment setup

```powershell
py -3.11 -m venv venv
venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

For a VS Code Python environment, select `venv\Scripts\python.exe`.

## Canonical correction commands

Run from the repository root:

```powershell
python 02_code/python/19_generate_corrections.py
python 02_code/python/20_reconcile_models.py
python 02_code/python/21_corrected_2030_scenario.py
python 02_code/python/17_health_impact.py
python 02_code/python/18_economic_impact.py
```

The GEE script `02_code/gee/04_collection2_corrected.js` is intended to be run in Google Earth Engine. It requires access to the project asset named in the script.

## Key integrity notes

- Random 80/20 model metrics are not spatial-validation metrics.
- Corrected spatial metrics use latitude bins and five-fold `GroupKFold`.
- Legacy `shift(1)` neighbour features are not geographic neighbours and must not be used for a leakage-safe result.
- The 2010 NDVI anomaly remains unchanged until original scenes and metadata are available.
- Grid-cell areas are clipped and variable; use actual projected area values, not uniform grid area.
- The 2030 analysis predicts LST only. It does not provide a validated green-space forecast.
- Health/economic estimates are exploratory and assumption-based.

## Reproducibility limitations

Exact reproduction requires original Landsat rasters or GEE task exports, scene/acquisition metadata, a public or shared boundary asset, gridded population data, and model environment details. The repository alone is sufficient for canonical tabular recalculation but not for independent satellite processing.
