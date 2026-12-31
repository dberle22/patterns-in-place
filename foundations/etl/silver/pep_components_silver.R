# Verify the source accounting within each vintage before publishing the
# long county series. The two 2020 vintages have separate opening populations.
source(file.path("foundations", "etl", "R", "generic_functions.R"))
if (file.exists(".Renviron")) readRenviron(".Renviron")
db_path <- get_env_path("DB_PATH")
if (is.na(db_path)) stop("Set DB_PATH before building PEP Silver.")

con <- DBI::dbConnect(duckdb::duckdb(), dbdir = db_path)
tryCatch(
  DBI::dbWithTransaction(con, {
    issues <- DBI::dbGetQuery(con, "
      WITH county AS (
        SELECT *, lag(population) OVER (
          PARTITION BY vintage, state_fips, county_fips ORDER BY year
        ) AS prior_population,
        count(*) OVER (PARTITION BY vintage, state_fips, county_fips, year) AS key_count
        FROM staging.pep_components
        WHERE sumlev = '050'
      )
      SELECT vintage, year, state_fips || county_fips AS county_geoid
      FROM county
      WHERE key_count <> 1
         OR NOT coalesce(regexp_full_match(state_fips || county_fips, '[0-9]{5}'), false)
         OR (population - coalesce(april_estimates_base, prior_population)) IS DISTINCT FROM population_change
         OR (births - deaths) IS DISTINCT FROM natural_increase
         OR (international_migration + domestic_migration) IS DISTINCT FROM net_migration
         OR (natural_increase + net_migration + residual) IS DISTINCT FROM population_change
      ORDER BY vintage, year, county_geoid LIMIT 10
    ")
    if (nrow(issues) > 0L) {
      print(issues)
      stop("PEP county key or within-vintage accounting failed.")
    }

    DBI::dbExecute(con, "CREATE SCHEMA IF NOT EXISTS silver")
    DBI::dbExecute(con, "
      CREATE OR REPLACE TABLE silver.pep_components AS
      SELECT state_fips || county_fips AS county_geoid, county_name, vintage, year,
             component, CASE WHEN component = 'population' THEN period_end ELSE period_start END AS period_start,
             period_end, people, source_file
      FROM staging.pep_components
      UNPIVOT (people FOR component IN (
        population, population_change, births, deaths, natural_increase,
        international_migration, domestic_migration, net_migration, residual
      ))
      WHERE sumlev = '050'
    ")
  }),
  finally = DBI::dbDisconnect(con, shutdown = TRUE)
)
