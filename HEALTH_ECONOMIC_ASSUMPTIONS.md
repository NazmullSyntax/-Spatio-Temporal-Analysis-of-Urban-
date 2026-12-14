# Health and Economic Assumptions

## Interpretation

The health and economic impact assessment is presented as an exploratory scenario analysis to illustrate the potential consequences of increasing urban heat exposure. The estimates are based on published literature, available secondary data, and explicitly stated assumptions. They are not intended to represent observed or locally validated mortality, hospitalization, or economic-loss statistics for Dhaka.

Satellite-derived Land Surface Temperature is not equivalent to human-level air temperature or individual heat exposure.

## Assumption table

| Variable | Existing value | Original source URL | Source description | Calculation method | Classification | Limitations | Uncertainty | Recommended academic interpretation |
|---|---:|---|---|---|---|---|---|---|
| Heat threshold | 30 C | None recorded | Project-assigned threshold | Grid LST minus 30 C | Assumed | No Dhaka exposure threshold | High | Illustrative threshold, not physiological or local threshold |
| Mortality coefficient | 2% per C | Literature names only: Gasparrini et al. (2015) | Relative health coefficient from external literature | Baseline mortality rate x (1 + 0.02 x degrees above threshold) | Literature-derived value, transfer not verified | Exact study, DOI, and transferability incomplete | High | Potential association estimate only |
| Hospitalization coefficient | 1% per C | Literature names only: Burkart et al. (2011) | Relative health coefficient | Baseline hospital rate x (1 + 0.01 x degrees above threshold) | Literature-derived value, transfer not verified | Exact source and Dhaka applicability incomplete | High | Potential implication only |
| ED visit coefficient | 5% per C | WHO general climate-health page: https://www.who.int/news-room/fact-sheets/detail/climate-change-and-health | General heat-health context | Baseline ED rate x (1 + 0.05 x degrees above threshold) | Assumed | WHO page does not support exact 5% coefficient | High | Do not attribute exact coefficient to WHO |
| Baseline heat mortality rate | 5/100k/year | Not recorded | Bangladesh/WHO comment in script | Multiply rate by population | Assumed | Not Dhaka surveillance data | High | No confirmed local death count |
| Baseline hospitalization rate | 50/100k/year | Not recorded | Project assumption | Multiply rate by population | Assumed | No local hospital dataset | High | No confirmed local hospitalization count |
| Baseline ED visit rate | 200/100k/year | Not recorded | Project assumption | Multiply rate by population | Assumed | No local ED dataset | High | No confirmed local ED visit count |
| 2030 population | 25,000,000 | No source URL | City population scenario | Uniform allocation across available cells | Assumed | Not spatially resolved | High | City-wide assumption, not gridded population |
| Population per cell | 25,000,000 / cell count | No source URL | Uniform distribution | Equal population in each grid row | Assumed | Ignores neighborhood population and infrastructure | High | Scenario denominator only |
| 2030 LST scenario | Model output | Existing project data and corrected script | Gradient Boosting extrapolation | Train <=2020; predict 2025 and 2030 features | Model-derived scenario | Extrapolation and sparse night-LST coverage | Medium to high | Illustrative model scenario, not forecast certainty |
| Cooling electricity per capita | 500 kWh/year | No source URL | Project assumption | Population x 500 x 40% cooling share | Assumed | Not utility-validated | High | Illustrative electricity sensitivity |
| Electricity tariff | $0.08/kWh | No source URL | Project approximation | Extra kWh x tariff | Assumed | Exchange and tariff assumptions | High | Indicative electricity cost only |
| Electricity elasticity | 4% per C | IEA (2020) referenced only | Project literature claim | 4% x modelled temperature change | Literature-derived, source transfer not verified | Exact IEA item missing | High | Do not claim IEA locally validates Dhaka |
| Outdoor workforce share | 30% | No source URL | Project assumption | Population x 30% | Assumed | Workforce structure unverified | High | Potential exposure denominator |
| Productivity loss | 2% per C | ILO (2019) referenced only | Project literature claim | Wage bill x productivity coefficient x temperature change | Literature-derived, source transfer not verified | Exact ILO item and threshold missing | High | Potential socioeconomic consequence |
| Average annual wage | $2400 | No source URL | Project approximation | Outdoor workers x wage | Assumed | Wage source and year missing | High | Indicative, not measured earnings |
| Value of statistical life | $100,000 | No source URL | Project assumption | Health deaths x VSL | Assumed | VSL not Dhaka-validated | High | Illustrative economic valuation |
| Hospital cost | $200/case | No source URL | Project assumption | Hospitalizations x cost | Assumed | No treatment-cost source | High | Illustrative case cost |
| ED visit cost | $50/case | No source URL | Project assumption | ED visits x cost | Assumed | No tariff/source | High | Illustrative case cost |
| BDT conversion | 110 BDT/USD | No source URL | Project approximation | USD cost x 110 | Assumed | Exchange-rate date missing | High | Approximate currency conversion |
