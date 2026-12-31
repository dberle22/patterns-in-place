-- Use the QS1 region seed as the statewide county spine. A county without
-- 2023 CBSA membership stays in the result, as does a missing ACS endpoint.
WITH seed AS (
  SELECT county_geoid, county_name, redc_region, __DOWNSTATE__ AS downstate
  FROM read_csv('__SEED_PATH__', types = {'county_geoid': 'VARCHAR'})
),
membership AS (
  SELECT county_geoid, cbsa_code, cbsa_name
  FROM silver.xwalk_cbsa_county
  WHERE vintage = 2023 AND state_fips = '36'
)
SELECT s.*, m.cbsa_code, m.cbsa_name,
  a.pop_total AS pop_a,
  b.pop_total AS pop_b,
  b.pop_total - a.pop_total AS pop_change,
  (b.pop_total - a.pop_total) / NULLIF(a.pop_total, 0) AS growth_rate
FROM seed AS s
LEFT JOIN membership AS m USING (county_geoid)
LEFT JOIN gold.population_demographics AS a
  ON a.geo_level = 'county' AND a.geo_id = s.county_geoid AND a.year = __YEAR_A__
LEFT JOIN gold.population_demographics AS b
  ON b.geo_level = 'county' AND b.geo_id = s.county_geoid AND b.year = __YEAR_B__
ORDER BY s.county_geoid
