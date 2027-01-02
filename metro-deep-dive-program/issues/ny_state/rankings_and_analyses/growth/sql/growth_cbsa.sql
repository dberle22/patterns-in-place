-- Select CBSAs by NY membership, then retain every member county for the full rollup.
-- LEFT JOINs preserve missing observations for the notebook's coverage checks.
WITH membership AS (
  SELECT cbsa_code, cbsa_name, cbsa_type, county_geoid, state_fips
  FROM silver.xwalk_cbsa_county
  WHERE vintage = 2023
),
ny_cbsas AS (
  SELECT DISTINCT cbsa_code, cbsa_name,
    CASE cbsa_type
      WHEN 'Metropolitan Statistical Area' THEN 'metro'
      WHEN 'Micropolitan Statistical Area' THEN 'micro'
    END AS cbsa_type
  FROM membership
  WHERE state_fips = '36'
),
county_rollup AS (
  SELECT m.cbsa_code,
    COUNT(*) AS county_count,
    COUNT(a.pop_total) AS county_count_a,
    COUNT(b.pop_total) AS county_count_b,
    SUM(a.pop_total) AS county_pop_a,
    SUM(b.pop_total) AS county_pop_b,
    SUM(a.pop_total) FILTER (WHERE m.state_fips = '36') AS ny_pop_a,
    SUM(b.pop_total) FILTER (WHERE m.state_fips = '36') AS ny_pop_b,
    STRING_AGG(DISTINCT m.state_fips, ', ' ORDER BY m.state_fips) AS member_states
  FROM membership AS m
  JOIN ny_cbsas AS n USING (cbsa_code)
  LEFT JOIN gold.population_demographics AS a
    ON a.geo_level = 'county' AND a.geo_id = m.county_geoid AND a.year = __YEAR_A__
  LEFT JOIN gold.population_demographics AS b
    ON b.geo_level = 'county' AND b.geo_id = m.county_geoid AND b.year = __YEAR_B__
  GROUP BY m.cbsa_code
)
SELECT n.*, c.* EXCLUDE (cbsa_code),
  a.pop_total AS pop_a,
  b.pop_total AS pop_b,
  b.pop_total - a.pop_total AS pop_change,
  (b.pop_total - a.pop_total) / NULLIF(a.pop_total, 0) AS growth_rate,
  ny_pop_b - ny_pop_a AS ny_pop_change,
  (ny_pop_b - ny_pop_a) / NULLIF(ny_pop_a, 0) AS ny_growth_rate
FROM ny_cbsas AS n
JOIN county_rollup AS c USING (cbsa_code)
LEFT JOIN gold.population_demographics AS a
  ON a.geo_level = 'cbsa' AND a.geo_id = n.cbsa_code AND a.year = __YEAR_A__
LEFT JOIN gold.population_demographics AS b
  ON b.geo_level = 'cbsa' AND b.geo_id = n.cbsa_code AND b.year = __YEAR_B__
ORDER BY growth_rate DESC, cbsa_code
