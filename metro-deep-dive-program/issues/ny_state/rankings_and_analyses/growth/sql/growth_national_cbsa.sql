-- Match the Phase 0 universe: the 2023 CBSA dimension, including Puerto Rico,
-- with usable data at both endpoints. Percentile is the share of the same type
-- with strictly lower growth, so tied CBSAs receive the same percentile.
WITH growth AS (
  SELECT d.geo_id AS cbsa_code, d.cbsa_name, d.cbsa_type_short AS cbsa_type,
    d.region_name AS census_region, d.state_fips,
    a.pop_total AS pop_a, b.pop_total AS pop_b,
    b.pop_total - a.pop_total AS pop_change,
    (b.pop_total - a.pop_total) / a.pop_total AS growth_rate
  FROM gold.dim_geo AS d
  JOIN gold.population_demographics AS a USING (geo_level, geo_id)
  JOIN gold.population_demographics AS b USING (geo_level, geo_id)
  WHERE d.geo_level = 'cbsa' AND a.year = __YEAR_A__ AND b.year = __YEAR_B__
    AND a.pop_total > 0 AND b.pop_total IS NOT NULL
)
SELECT *,
  -- Define peer size from the baseline, before the growth being compared.
  CASE
    WHEN pop_a < 250000 THEN 'Under 250,000'
    WHEN pop_a < 500000 THEN '250,000–499,999'
    WHEN pop_a < 1000000 THEN '500,000–999,999'
    ELSE '1,000,000 or more'
  END AS size_band,
  (RANK() OVER (PARTITION BY cbsa_type ORDER BY growth_rate) - 1)
    / COUNT(*) OVER (PARTITION BY cbsa_type) AS national_percentile
FROM growth
ORDER BY cbsa_type, growth_rate DESC, cbsa_code
