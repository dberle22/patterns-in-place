-- Regional rows sum the Series Intro's county seed. NYC uses the five counties
-- in the seed's NYC region and overlaps Downstate. State and US use Gold totals.
WITH seed AS (
  SELECT county_geoid, redc_region, __DOWNSTATE__ AS downstate
  FROM read_csv('__SEED_PATH__', types = {'county_geoid': 'VARCHAR'})
),
county_groups AS (
  SELECT county_geoid, CASE WHEN downstate THEN 'Downstate' ELSE 'Rest of State' END AS geography
  FROM seed
  UNION ALL
  SELECT county_geoid, 'NYC (five counties)' FROM seed WHERE redc_region = 'New York City'
),
county_pop AS (
  SELECT g.geography, p.year, SUM(p.pop_total) AS population
  FROM county_groups AS g
  JOIN gold.population_demographics AS p ON p.geo_id = g.county_geoid
  WHERE p.geo_level = 'county' AND p.year IN (__YEAR_A__, __YEAR_B__)
  GROUP BY g.geography, p.year
),
series AS (
  SELECT * FROM county_pop
  UNION ALL
  SELECT CASE WHEN geo_level = 'US' THEN 'US' ELSE 'NY State' END, year, pop_total
  FROM gold.population_demographics
  WHERE year IN (__YEAR_A__, __YEAR_B__)
    AND ((geo_level = 'US' AND geo_id = '1') OR (geo_level = 'state' AND geo_id = '36'))
)
SELECT a.geography, __YEAR_A__ AS year_a, __YEAR_B__ AS year_b,
  a.population AS pop_a, b.population AS pop_b,
  b.population - a.population AS pop_change,
  (b.population - a.population) / NULLIF(a.population, 0) AS growth_rate
FROM series AS a
JOIN series AS b USING (geography)
WHERE a.year = __YEAR_A__ AND b.year = __YEAR_B__
ORDER BY geography
