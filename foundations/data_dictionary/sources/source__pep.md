# Census Population Estimates Program

## Overview

The Census Population Estimates Program (PEP) publishes resident population and components of change as vintages. Each vintage uses its own population base and source geography. The [Growth Ranking foundations spec](../../etl/PEP_COMPONENTS_SPEC.md) lists the county input URLs, paired state files, and format documentation.

## Coverage Matrix

| Vintage | Period published | County geography | Stage |
|---|---|---|---|
| V2020 evaluation estimates | April 2010 to July 2020 | Source counties and county equivalents, including legacy Connecticut counties | `staging.pep_components` |
| V2025 estimates | April 2020 to July 2025 | Source counties and county equivalents, including Connecticut planning regions | `staging.pep_components` |

The November 2024 [NST-EST2020INT-POP workbook](https://www2.census.gov/programs-surveys/popest/tables/2010-2020/intercensal/national/nst-est2020int-pop.xlsx) provides a separate resident population series for the U.S., four Census regions, 50 states, DC and Puerto Rico on 2020 boundaries. It contains the April 1, 2010 estimates base, July 1 intercensal estimates for 2010–2019, and the April 1, 2020 Census count. [Census release page](https://www.census.gov/data/tables/time-series/demo/popest/intercensal-2010-2020-national.html)

## Source Contract

County all-data CSVs contain state summary rows and county rows. Separate state CSVs provide an independent reference for staging checks. The county components files cover the 50 states and DC.

## Staging Shape

See the [staging table contract](../layers/staging/staging__pep_components.md) for keys, measures, and checks.

See the [intercensal staging contract](../layers/staging/staging__pep_intercensal_population.md) for workbook layout and provenance.

## Staging To Silver

The [county component series](../layers/silver/silver__pep_components.md) validates arithmetic within vintage and retains both vintages at 2020. The [2023 CBSA rollup](../layers/gold/gold__pep_cbsa_components.md) flags incomplete membership.

The [intercensal population table](../layers/silver/silver__pep_intercensal_population.md) keeps the workbook's published stocks in a separate geography-by-date series.

## Transformation Notes

Dates represent source periods ending July 1, exclusive for change components. The 2020 component row in V2020 spans a full year. In V2025 it starts April 1. The article's continuous interval sum uses the full V2020 interval and then starts V2025 components in 2021.

## Data Quality Expectations

The staged NY county sums and statewide rows should match the same-vintage national state file for every retained measure. Review county counts and geography changes separately for each vintage.

## Operational Notes

Run [`get_pep_components.R`](../../etl/staging/get_pep_components.R) from the repo root with `DB_PATH` set. Set `PEP_RAW_DIR` to a persistent cache if desired. Files otherwise download to the R session's temporary directory.

## Known Gaps

County equivalents in Connecticut change between vintages. Verify complete membership before publishing totals on the 2023 CBSA boundaries. The input county components files omit Puerto Rico municipios.
