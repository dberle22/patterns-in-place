-- Use the promoted 2023 CBSA rollup. Sum the Series Intro's NY county seed
-- separately for statewide and disjoint regional benchmarks.
WITH ny_cbsas AS (
    SELECT DISTINCT cbsa_code
    FROM silver.xwalk_cbsa_county
    WHERE vintage = 2023 AND state_fips = '36'
), seed AS (
    SELECT county_geoid,
        CASE WHEN redc_region = 'New York City' THEN 'NYC (five counties)'
             WHEN __DOWNSTATE__ THEN 'Downstate outside NYC'
             ELSE 'Rest of State' END AS geography
    FROM read_csv('__SEED_PATH__', types = {'county_geoid': 'VARCHAR'})
), region_members AS (
    SELECT * FROM seed
    UNION ALL
    SELECT county_geoid, 'NY State' FROM seed
), ny_pep AS (
    SELECT county_geoid, vintage, year, component, period_start, period_end, people
    FROM silver.pep_components
    WHERE starts_with(county_geoid, '36')
), periods AS (
    SELECT DISTINCT vintage, year, component, period_start, period_end
    FROM ny_pep
), regional AS (
    SELECT 'benchmark' AS geography_type, m.geography AS geo_id, m.geography,
        d.*, count(*) AS expected_counties, count(p.people) AS matched_counties,
        CASE WHEN count(p.people) = count(*) THEN sum(p.people)::BIGINT END AS people
    FROM region_members AS m CROSS JOIN periods AS d
    LEFT JOIN ny_pep AS p
        ON p.county_geoid = m.county_geoid AND p.vintage = d.vintage
        AND p.year = d.year AND p.component = d.component
    GROUP BY ALL
), annual AS (
    SELECT 'cbsa' AS geography_type, cbsa_code AS geo_id, cbsa_name AS geography,
        vintage, year, component, period_start, period_end, expected_counties, matched_counties, people
    FROM gold.pep_cbsa_components JOIN ny_cbsas USING (cbsa_code)
    UNION ALL
    SELECT * FROM regional
)
-- Keep both July 2020 stocks. The partial April-to-July change intervals
-- are excluded from annual views and decade component totals.
SELECT * FROM annual
WHERE component = 'population'
    OR (component IN (
        'population_change', 'natural_increase', 'domestic_migration',
        'international_migration', 'residual'
    ) AND period_start = period_end - INTERVAL 1 YEAR)
ORDER BY geography_type, geo_id, vintage, year, component
