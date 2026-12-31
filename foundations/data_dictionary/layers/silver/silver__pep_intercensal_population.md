# Data Dictionary: silver.pep_intercensal_population

One published resident population per `(geography, observation_date)`. See the [YAML contract](silver__pep_intercensal_population.yml) for columns and the [staging contract](../staging/staging__pep_intercensal_population.md) for workbook provenance.

Silver removes the workbook's leading dots and classifies geographies as nation, region, state or territory. The state level includes DC. National and regional totals come directly from their published rows. The table uses separate observation types for the April 2010 estimates base, July 2010–2019 intercensal estimates, and April 2020 Census count.

Run `Rscript foundations/etl/silver/pep_intercensal_population_silver.R` after staging. The build requires the complete set of 57 geographies and 12 dates, with positive whole-person totals and unique keys. All 684 Silver totals were checked against the workbook, including all 12 dates for New York and the U.S.
