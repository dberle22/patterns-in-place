# Data Dictionary: silver.pep_components

One row per `(county_geoid, vintage, year, component)` for the 50 states and DC. See the [YAML contract](silver__pep_components.yml) for columns and the [source contract](../../sources/source__pep.md) for input files and period definitions.

The table has 480,933 unique rows and no missing measures. The nine measures are July population, population change, births, deaths, natural increase, net international migration, net domestic migration, net migration, and residual. The population row uses a July 1 point date. Component rows cover the interval up to July 1, exclusive.

All 53,437 county-vintage-year observations pass the opening-to-closing population check and the natural increase, net migration, and total change identities. The July 2012 to July 2022 accounting check across vintages passes for all 3,135 counties with both endpoints, including all 62 NY counties. The NY population change of +138,663 combines −646,823 in reported population change with a separate July 2020 vintage difference of +785,486.
