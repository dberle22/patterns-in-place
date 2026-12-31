-- Print a small affordability query from a downloaded release directory.
-- Needs only the DuckDB CLI (https://duckdb.org/docs/installation/).
-- Run from the folder holding the downloaded release files:
--   duckdb -c ".read path/to/quickstart.sql"

SELECT geo_name, annualized_median_rent, rent_to_income
FROM 'affordability_wide.parquet'
WHERE year = 2024
ORDER BY rent_to_income DESC
LIMIT 10;
