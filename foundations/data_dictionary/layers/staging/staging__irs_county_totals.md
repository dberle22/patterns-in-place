# Data Dictionary: staging.irs_county_totals

Published domestic county summary rows from 26 IRS SOI county files for destination filing years 2012–2024. The [staging script](../../../etl/staging/get_irs_county_totals.R) keeps one row per `(county_geoid, dest_year, direction, bucket)`, along with the earlier filing year, source filename, original summary label and codes, raw returns (`n1`), exemptions (`n2`) and AGI in thousands of dollars (`agi`).

The inflow county is the Y2 destination. The outflow county is the Y1 origin. The other side identifies `us` (97/000), `same_state` (97/001) or `different_state` (97/003). Source state summary rows have no county key. A missing source row stays absent and the suppression value `-1` is retained in staging.

The first load has 239,713 unique rows and no raw nulls. The three summary codes agree with their labels in all files. All three measures are suppressed together in 2,489 rows. The new 2022–2023 and 2023–2024 files contribute 18,008 and 17,969 rows. All 62 NY counties have all six direction/bucket rows each year.

Run the staging script from the repo root with `DB_PATH`. `IRS_COUNTY_TOTALS_RAW_DIR` can retain the original CSVs across refreshes.
