-- Cross each 2023 CBSA member with the published PEP periods. The LEFT JOIN
-- preserves missing member counties, so an incomplete CBSA cannot read as a total.
CREATE OR REPLACE TABLE gold.pep_cbsa_components AS
WITH periods AS (
    SELECT DISTINCT vintage, year, component, period_start, period_end
    FROM silver.pep_components
), members AS (
    SELECT cbsa_code, cbsa_name, county_geoid
    FROM silver.xwalk_cbsa_county
    WHERE vintage = 2023
)
SELECT
    m.cbsa_code,
    m.cbsa_name,
    p.vintage,
    p.year,
    p.component,
    p.period_start,
    p.period_end,
    count(*) AS expected_counties,
    count(s.people) AS matched_counties,
    CASE WHEN count(s.people) = count(*) THEN sum(s.people)::BIGINT END AS people
FROM members m
CROSS JOIN periods p
LEFT JOIN silver.pep_components s
    ON s.county_geoid = m.county_geoid
    AND s.vintage = p.vintage AND s.year = p.year AND s.component = p.component
GROUP BY ALL;
