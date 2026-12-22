-- Patterns in Place: Metro & Micro Panel v2026.2
-- The 20 most industry-concentrated CBSAs in the 2020-2024 ACS (panel year 2024),
-- with the largest and second-largest of all 13 ACS industry sectors.
-- Run from a directory holding the Zenodo v2026.2 files:
--   duckdb -c ".read query.sql"   (after cd-ing into the release directory)

WITH cbsa_type AS (
    SELECT DISTINCT cbsa_code, cbsa_type_short
    FROM 'cbsa_county_crosswalk.parquet'
),
y AS (
    SELECT e.*, t.cbsa_type_short
    FROM 'economics_industry_wide.parquet' AS e
    JOIN cbsa_type AS t ON t.cbsa_code = e.geo_id
    WHERE e.year = 2024
),
sectors AS (
    UNPIVOT (SELECT geo_id, COLUMNS('^pct_acs_ind_') FROM y)
    ON COLUMNS('^pct_acs_ind_') INTO NAME field VALUE share
),
ranked AS (
    SELECT geo_id, field, share,
           row_number() OVER (PARTITION BY geo_id ORDER BY share DESC) AS sector_rank
    FROM sectors
),
labels(field, sector) AS (
    VALUES ('pct_acs_ind_ag_mining', 'Agriculture and mining'),
           ('pct_acs_ind_construction', 'Construction'),
           ('pct_acs_ind_manufacturing', 'Manufacturing'),
           ('pct_acs_ind_wholesale', 'Wholesale trade'),
           ('pct_acs_ind_retail', 'Retail trade'),
           ('pct_acs_ind_transport_util', 'Transportation and utilities'),
           ('pct_acs_ind_information', 'Information'),
           ('pct_acs_ind_finance_real', 'Finance and real estate'),
           ('pct_acs_ind_professional', 'Professional and scientific'),
           ('pct_acs_ind_educ_health', 'Education and health care'),
           ('pct_acs_ind_arts_accomm_food', 'Arts, accommodation and food'),
           ('pct_acs_ind_other_services', 'Other services'),
           ('pct_acs_ind_public_admin', 'Public administration')
),
top_two AS (
    SELECT r.geo_id,
           any_value(l.sector) FILTER (WHERE r.sector_rank = 1) AS largest_sector,
           any_value(r.share)  FILTER (WHERE r.sector_rank = 1) AS largest_share,
           any_value(l.sector) FILTER (WHERE r.sector_rank = 2) AS second_sector,
           any_value(r.share)  FILTER (WHERE r.sector_rank = 2) AS second_share
    FROM ranked AS r
    JOIN labels AS l USING (field)
    WHERE r.sector_rank <= 2
    GROUP BY r.geo_id
)
SELECT
    rank() OVER (ORDER BY y.acs_industry_concentration_hhi DESC) AS hhi_rank,
    y.geo_id,
    y.geo_name,
    y.cbsa_type_short,
    y.acs_ind_total_emp,
    y.acs_industry_concentration_hhi,
    t.largest_sector,
    t.largest_share,
    t.second_sector,
    t.second_share,
    (SELECT median(acs_industry_concentration_hhi) FROM y) AS median_hhi_all_cbsas
FROM y
JOIN top_two AS t USING (geo_id)
ORDER BY hhi_rank
LIMIT 20;
