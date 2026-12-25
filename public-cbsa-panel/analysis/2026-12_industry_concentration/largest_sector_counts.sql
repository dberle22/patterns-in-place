-- Patterns in Place: Metro & Micro Panel v2026.2
-- Context for query.sql: how often each of the 13 ACS sectors is the largest, among all
-- 935 CBSAs and among the most concentrated, with the median education and health share.
-- Run from a directory holding the Zenodo v2026.2 files:
--   duckdb -c ".read largest_sector_counts.sql"

WITH y AS (
    SELECT * FROM 'economics_industry_wide.parquet' WHERE year = 2024
),
sectors AS (
    UNPIVOT (SELECT geo_id, acs_industry_concentration_hhi, COLUMNS('^pct_acs_ind_') FROM y)
    ON COLUMNS('^pct_acs_ind_') INTO NAME field VALUE share
),
largest AS (
    SELECT geo_id,
           any_value(acs_industry_concentration_hhi) AS hhi,
           arg_max(field, share) AS largest_field
    FROM sectors
    GROUP BY geo_id
),
ranked AS (
    SELECT *, rank() OVER (ORDER BY hhi DESC) AS hhi_rank FROM largest
)
SELECT
    replace(largest_field, 'pct_acs_ind_', '') AS largest_sector,
    count(*)                                   AS all_cbsas,
    count(*) FILTER (WHERE hhi_rank <= 50)     AS top_50,
    count(*) FILTER (WHERE hhi_rank <= 20)     AS top_20,
    (SELECT median(pct_acs_ind_educ_health) FROM y) AS median_educ_health_share_all_cbsas
FROM ranked
GROUP BY largest_field
ORDER BY all_cbsas DESC;
