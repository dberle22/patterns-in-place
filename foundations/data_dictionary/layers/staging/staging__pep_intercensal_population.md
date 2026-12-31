# Data Dictionary: staging.pep_intercensal_population

One row per published geography and observation date in [NST-EST2020INT-POP](../../sources/source__pep.md). The November 2024 workbook has 57 geography rows and 12 date columns, for 684 observations. Staging keeps the geographic labels with their leading dots, population values, and measure headings. It omits the blank spacer and workbook notes.

| Column | Description |
|---|---|
| `source_file`, `source_url`, `source_sheet` | Census workbook filename, download URL, and worksheet name |
| `source_row` | Excel row number, so the published cell can be located with its date |
| `source_geography` | Geography label as printed in the workbook |
| `observation_date` | April 1, 2010, July 1 of 2010–2019, or April 1, 2020 |
| `source_measure` | Published header for the estimates base, July estimate, or Census count |
| `population` | Published resident population, read as numeric |

Run `Rscript foundations/etl/staging/get_pep_intercensal_population.R` from the repo root with `DB_PATH` set and `readxl`, `DBI`, and `duckdb` available. Set `PEP_RAW_DIR` to reuse a downloaded workbook. The workbook used to verify the first load had SHA-256 `0b828e111e32c9233434fc872f3cf450119515babb7794e9ff0370bf017e0d3d`.
