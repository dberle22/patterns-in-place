# Publish the IRS's domestic summary totals at county/period/direction/bucket
# grain. In these files a suppressed summary has -1 in all three measures.
source(file.path("foundations", "etl", "R", "generic_functions.R"))
if (file.exists(".Renviron")) readRenviron(".Renviron")
db_path <- get_env_path("DB_PATH")
if (is.na(db_path)) stop("Set DB_PATH before building IRS county totals Silver.")

con <- DBI::dbConnect(duckdb::duckdb(), dbdir = db_path)
tryCatch(
  DBI::dbWithTransaction(con, {
    issues <- DBI::dbGetQuery(con, "
      SELECT count(*) AS rows,
             count(DISTINCT (county_geoid, dest_year, direction, bucket)) AS keys,
             count_if(
                NOT coalesce(regexp_full_match(county_geoid, '[0-9]{5}'), false)
                OR dest_year IS DISTINCT FROM origin_year + 1
                OR coalesce(direction, '') NOT IN ('in', 'out')
                OR coalesce(bucket, '') NOT IN ('us', 'same_state', 'different_state')
                OR n1 IS NULL OR n2 IS NULL OR agi IS NULL
                OR n1 < -1 OR n2 < -1
                OR (n1 = -1) IS DISTINCT FROM (n2 = -1)
                OR (n1 = -1) IS DISTINCT FROM (agi = -1)
             ) AS invalid
      FROM staging.irs_county_totals
    ")
    if (issues$rows == 0 || issues$rows != issues$keys || issues$invalid != 0) {
      print(issues)
      stop("IRS county totals key or disclosure checks failed.")
    }

    DBI::dbExecute(con, "CREATE SCHEMA IF NOT EXISTS silver")
    DBI::dbExecute(con, "
      CREATE OR REPLACE TABLE silver.irs_county_totals AS
      SELECT county_geoid, origin_year, dest_year, direction, bucket,
             nullif(n1, -1) AS n_returns, nullif(n2, -1) AS n_exemptions,
             nullif(agi, -1) AS agi_thousands, n1 = -1 AS suppressed,
             CASE WHEN dest_year < 2023 THEN 2012 ELSE 2023 END AS series_start_dest_year,
             source_file
      FROM staging.irs_county_totals
    ")
  }),
  finally = DBI::dbDisconnect(con, shutdown = TRUE)
)
