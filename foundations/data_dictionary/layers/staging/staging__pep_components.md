# Data Dictionary: staging.pep_components

## Grain and coverage

One wide row per `(vintage, sumlev, state_fips, county_fips, year)`. `040` identifies state summaries with county FIPS `000`, and `050` identifies counties and county equivalents. The first load contains 54,304 rows and 20 columns.

| Vintage | Years | Counties per year | State summaries per year | Connecticut county equivalents per year |
|---|---|---:|---:|---|
| V2020 | 2010–2020 | 3,143 | 51 | 8 legacy counties |
| V2025 | 2020–2025 | 3,144 | 51 | 9 planning regions |

## Columns

| Columns | Meaning |
|---|---|
| `vintage`, `year` | Census estimate vintage and July 1 endpoint year |
| `sumlev`, `state_fips`, `county_fips`, `state_name`, `county_name` | Source geography, with codes preserved as padded strings |
| `source_file` | Published CSV name |
| `period_start`, `period_end` | Inclusive start and exclusive end of the component interval, from April 1 to July 1 in the first year and from July 1 to July 1 thereafter |
| `april_estimates_base` | April 1 opening stock on the first row of each vintage and geography, null in subsequent years |
| `population`, `population_change` | July 1 stock and published change over the component interval |
| `births`, `deaths`, `natural_increase`, `international_migration`, `domestic_migration`, `net_migration`, `residual` | Published component counts for the interval |

## Staging checks

The first load has no duplicate keys or missing measure values. The 62 NY counties sum exactly to the NY summary row and to the separate same-vintage Census state file for each of the nine measures across 17 vintage-year observations. Both April estimates bases also reconcile. July 2020 populations are 19,336,776 (V2020) and 20,122,262 (V2025) for NY. Both are preserved with their source labels and periods.

See the [source contract](../../sources/source__pep.md) for provenance and the refresh command.
