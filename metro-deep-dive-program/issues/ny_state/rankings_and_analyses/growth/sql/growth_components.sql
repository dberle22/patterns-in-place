-- pep_annual is the checked input from growth_annual.sql. The July 2020
-- revision is a stock difference, separate from all changes and residuals.
WITH totals AS (
    SELECT geography_type, geo_id, geography,
        max(people) FILTER (WHERE component = 'population' AND year = __START__ AND vintage = 2020) AS pop_a,
        max(people) FILTER (WHERE component = 'population' AND year = __END__ AND vintage = 2025) AS pop_b,
        max(people) FILTER (WHERE component = 'population' AND year = 2020 AND vintage = 2020) AS old_base,
        max(people) FILTER (WHERE component = 'population' AND year = 2020 AND vintage = 2025) AS new_base,
        sum(people) FILTER (WHERE component = 'natural_increase') AS natural_increase,
        sum(people) FILTER (WHERE component = 'domestic_migration') AS domestic_migration,
        sum(people) FILTER (WHERE component = 'international_migration') AS international_migration,
        sum(people) FILTER (WHERE component = 'residual') AS residual,
        sum(people) FILTER (WHERE component = 'population_change') AS population_change,
        count(people) FILTER (WHERE component = 'population_change') AS intervals
    FROM pep_annual
    WHERE (component = 'population' AND (
        (vintage = 2020 AND year IN (__START__, 2020))
        OR (vintage = 2025 AND year IN (2020, __END__))
    )) OR (component <> 'population' AND (
        (vintage = 2020 AND year BETWEEN __START__ + 1 AND 2020)
        OR (vintage = 2025 AND year BETWEEN 2021 AND __END__)
    ))
    GROUP BY geography_type, geo_id, geography
)
SELECT * EXCLUDE (old_base, new_base),
    new_base - old_base AS vintage_break,
    pop_b - pop_a AS stock_change
FROM totals
ORDER BY geography_type, geo_id
