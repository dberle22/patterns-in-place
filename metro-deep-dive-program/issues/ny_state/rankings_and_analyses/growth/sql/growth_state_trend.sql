-- Sum the Census state rows in the same PEP county releases used for
-- the component exhibit. Preserve both July 2020 stocks across vintages.
WITH states AS (
    SELECT vintage, year, state_fips, population
    FROM staging.pep_components
    WHERE sumlev = '040' AND year BETWEEN __START__ AND __END__
)
SELECT vintage, year, 'United States' AS geography, sum(population) AS population,
    count(population) AS matched_states, count(DISTINCT state_fips) AS distinct_states
FROM states
GROUP BY vintage, year
UNION ALL
SELECT vintage, year, 'New York', population, 1, 1
FROM states
WHERE state_fips = '36'
ORDER BY geography, vintage, year
