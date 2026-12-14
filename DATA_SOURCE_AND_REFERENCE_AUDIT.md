# Data Source and Reference Audit

## 1. Satellite and boundary sources

| Data or variable | Source name | Original URL | Publication or dataset information | Usage in project | Verification status | Limitations |
|---|---|---|---|---|---|
| Landsat Collection 2 scaling | USGS Landsat | https://www.usgs.gov/faqs/how-do-i-use-scale-factor-landsat-level-2-science-products | USGS official scaling guidance | Reflectance and thermal scaling | VERIFIED | Original products are not in the repository |
| Landsat Earth Engine migration | Google Earth Engine | https://developers.google.com/earth-engine/landsat_c1_to_c2 | GEE Collection 1 to Collection 2 migration guide | Collection IDs, bands, scaling, QA | VERIFIED | Script execution logs absent |
| Landsat Collection 2 archive | USGS Landsat Missions | https://www.usgs.gov/landsat-missions/landsat-collection-2-level-2-science-products | USGS official dataset documentation | Product type and algorithm context | VERIFIED | DOI and scene selection still need task logs |
| Dhaka boundary asset | GEE asset `projects/dhaka-green-space-thesis/assets/dhaka_boundary_shp` | Local asset; no public URL in repository | GEE FeatureCollection referenced by scripts | Study-area mask and export region | NOT PUBLICLY VERIFIABLE | Asset may require project credentials |
| GADM boundary | GADM | https://gadm.org/download_country.html | Global Administrative Areas | Background/boundary alternatives | PARTIALLY VERIFIED | The exact downloaded version and row used are not documented |
| Dhaka district shapefile | `01_data/raw/boundaries/dhaka_district.shp` | No source URL recorded | Local shapefile | 500 m grid and study-area boundary | NOT VERIFIABLE | Provenance and boundary category not documented |

## 2. Population and socioeconomic sources

| Data or variable | Source name | Original URL | Publication or dataset information | Usage | Verification status | Limitations |
|---|---|---|---|---|---|
| 2000-2025 city population | `01_data/raw/socioeconomic/dhaka_population.csv` | No URL in source file or scripts | Annual population: 10.5M to 23M; density: 7180 to 15720/km2 | Annual population merge | NOT VERIFIABLE | City-wide values only; repeated for every grid row |
| 2030 population | Script assumption | No source URL | 25,000,000 population assumption | 2030 feature and health/economic denominator | ASSUMED | Extrapolated, not a measured population forecast |
| 2030 uniform grid allocation | Project script | No source URL | 25,000,000 divided by available grid rows | Exploratory health/economic analysis | ASSUMED | Not spatial population distribution |

## 3. Health and economic references

| Data or variable | Source name | Original URL | Usage | Verification status | Limitation |
|---|---|---|---|---|---|
| 30 C heat threshold | Project script assumption | No original URL | Heat-burden threshold | ASSUMED | Not derived from a Dhaka-specific exposure relationship |
| 2% mortality increase per C | Gasparrini et al. (2015), referenced in scripts | No exact title/DOI URL found in project | Mortality coefficient | LITERATURE-DERIVED BUT NOT VERIFIED HERE | Not a Dhaka-specific coefficient |
| 1% hospitalization increase per C | Burkart et al. (2011), referenced in scripts | No exact DOI/title URL found in project | Hospitalization coefficient | LITERATURE-DERIVED BUT NOT VERIFIED HERE | The script's value is a conservative approximation |
| 5% ED visit increase per C | WHO (2021), referenced in scripts | https://www.who.int/news-room/fact-sheets/detail/climate-change-and-health | General heat/health context | PARTIAL | WHO page does not support the exact 5% coefficient |
| Baseline 5 deaths/100k/year | Project script assumption; WHO/BBS referenced in comments | No exact source | Baseline heat-mortality rate | ASSUMED / NOT LOCAL | No local mortality dataset |
| Baseline 50 hospitalizations/100k/year | Project script assumption | No exact source | Baseline hospitalization rate | ASSUMED / NOT LOCAL | No local hospital dataset |
| Baseline 200 ED visits/100k/year | Project script assumption | No exact source | Baseline ED visit rate | ASSUMED / NOT LOCAL | No local ED dataset |
| 500 kWh/capita/year | Project assumption | No exact source | Cooling electricity calculation | ASSUMED | Not validated against Bangladesh or Dhaka utility data |
| 40% cooling share | Project assumption | No exact source | Cooling electricity share | ASSUMED | Not local tariff/usage validation |
| 4% electricity change per C | IEA (2020), referenced in comments | No exact source URL | Electricity scenario | NOT VERIFIED | Exact IEA source and transferability are missing |
| 30% outdoor workforce | Project assumption | No exact source | Worker-exposure denominator | ASSUMED | Not based on a cited Dhaka workforce statistic |
| 2% productivity loss per C | ILO (2019), referenced in comments | No exact publication URL | Productivity scenario | NOT VERIFIED | Exact ILO publication and coefficient support are missing |
| $2400 annual wage | Project assumption | No exact source | Wage bill denominator | ASSUMED | Approximation, not validated local wage data |
| VSL $100,000 | Project assumption; WHO referenced in comments | No exact source | Death cost | ASSUMED | Not a locally validated Dhaka value |
| $200 hospitalization; $50 ED visit | Project assumptions | No exact source | Health cost | ASSUMED | Not local cost data |
| BDT/USD multiplier 110 | Project assumption | No exact source | Currency conversion | ASSUMED | Exchange-rate date and source missing |

## 4. Reference integrity conclusions

- USGS and Google Earth Engine scaling sources support the corrected formulas.
- The health/economic literature names are present, but exact URLs, bibliographic details, and the exact extracted coefficients are incomplete.
- The project must not claim that the health or economic coefficients are Dhaka-validated.
- The exact disclaimer in the project brief should accompany all health/economic outputs.
