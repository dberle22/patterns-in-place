-- Patterns in Place: Metro & Micro Panel v2026.1
-- The 20 most industry-concentrated CBSAs in the 2020-2024 ACS (panel year 2024),
-- with the largest of the four published sector shares.
-- Run from a directory holding the Zenodo v2026.1 files:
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
)
SELECT
    rank() OVER (ORDER BY acs_industry_concentration_hhi DESC) AS hhi_rank,
    geo_id,
    geo_name,
    cbsa_type_short,
    acs_ind_total_emp,
    acs_industry_concentration_hhi,
    pct_acs_ind_educ_health,
    pct_acs_ind_manufacturing,
    pct_acs_ind_professional,
    pct_acs_ind_arts_accomm_food,
    CASE greatest(pct_acs_ind_educ_health, pct_acs_ind_manufacturing,
                  pct_acs_ind_professional, pct_acs_ind_arts_accomm_food)
        WHEN pct_acs_ind_educ_health THEN 'Education and health care'
        WHEN pct_acs_ind_manufacturing THEN 'Manufacturing'
        WHEN pct_acs_ind_professional THEN 'Professional and scientific'
        ELSE 'Arts, accommodation and food'
    END AS largest_published_sector,
    (SELECT median(acs_industry_concentration_hhi) FROM y) AS median_hhi_all_cbsas
FROM y
ORDER BY hhi_rank
LIMIT 20;
