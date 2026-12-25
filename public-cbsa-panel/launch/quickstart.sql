-- The 10 US metro and micro areas with the least diverse employment (ACS 2020-2024).
-- acs_industry_concentration_hhi: 1/13 = jobs spread evenly across 13 sectors, 1 = one sector.
SELECT geo_name,
       round(acs_industry_concentration_hhi, 3)   AS concentration_hhi,
       round(100 * pct_acs_ind_educ_health, 1)    AS pct_educ_health,
       round(100 * pct_acs_ind_manufacturing, 1)  AS pct_manufacturing,
       round(100 * pct_acs_ind_professional, 1)   AS pct_professional
FROM 'economics_industry_wide.parquet'
WHERE year = 2024
ORDER BY acs_industry_concentration_hhi DESC
LIMIT 10;
