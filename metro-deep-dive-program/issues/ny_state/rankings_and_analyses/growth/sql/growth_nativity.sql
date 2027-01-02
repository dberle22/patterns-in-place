-- Use the published ACS B05002 native/foreign-born stocks. Gold CBSA rows
-- cover full 2023 membership. Regional rows use the same seed as QS1.
WITH ny_cbsas AS (
    SELECT DISTINCT cbsa_code
    FROM silver.xwalk_cbsa_county
    WHERE vintage = 2023 AND state_fips = '36'
), seed AS (
    SELECT county_geoid, redc_region, __DOWNSTATE__ AS downstate
    FROM read_csv('__SEED_PATH__', types = {'county_geoid': 'VARCHAR'})
), groups AS (
    SELECT county_geoid, CASE WHEN downstate THEN 'Downstate' ELSE 'Rest of State' END AS geography
    FROM seed
    UNION ALL
    SELECT county_geoid, 'NYC (five counties)' FROM seed WHERE redc_region = 'New York City'
), acs AS (
    SELECT 'cbsa' AS geography_type, geo_id, geo_name AS geography,
        year, pop_native AS native_born, pop_foreign_born AS foreign_born
    FROM gold.migration_wide JOIN ny_cbsas ON geo_id = cbsa_code
    WHERE geo_level = 'cbsa' AND year IN (__YEAR_A__, __YEAR_B__)
    UNION ALL
    SELECT 'benchmark', geography, geography, years.year,
        CASE WHEN count(pop_native) = count(*) THEN sum(pop_native) END,
        CASE WHEN count(pop_foreign_born) = count(*) THEN sum(pop_foreign_born) END
    FROM groups CROSS JOIN (VALUES (__YEAR_A__), (__YEAR_B__)) AS years(year)
    LEFT JOIN gold.migration_wide AS p
        ON p.geo_level = 'county' AND p.geo_id = county_geoid AND p.year = years.year
    GROUP BY geography, years.year
    UNION ALL
    SELECT 'benchmark', label, label, year, pop_native, pop_foreign_born
    FROM gold.migration_wide
    JOIN (VALUES ('state', '36', 'NY State'), ('US', '1', 'US')) AS labels(level, id, label)
        ON lower(geo_level) = lower(level) AND geo_id = id
    WHERE year IN (__YEAR_A__, __YEAR_B__)
)
SELECT geography_type, geo_id, any_value(geography) AS geography,
    max(native_born) FILTER (WHERE year = __YEAR_A__) AS native_a,
    max(native_born) FILTER (WHERE year = __YEAR_B__) AS native_b,
    max(foreign_born) FILTER (WHERE year = __YEAR_A__) AS foreign_a,
    max(foreign_born) FILTER (WHERE year = __YEAR_B__) AS foreign_b,
    native_b - native_a AS native_change,
    foreign_b - foreign_a AS foreign_change
FROM acs
GROUP BY geography_type, geo_id
ORDER BY geography_type, geo_id
