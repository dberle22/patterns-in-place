# Standardize the workbook's geography labels and observation types without
# recasting the April benchmarks as July estimates or mixing PEP vintages.
source(file.path("foundations", "etl", "R", "generic_functions.R"))
if (!nzchar(Sys.getenv("DB_PATH")) && file.exists(".Renviron")) readRenviron(".Renviron")
db_path <- get_env_path("DB_PATH")
if (is.na(db_path)) stop("Set DB_PATH before building intercensal population Silver.")

build_intercensal_population <- function(con) {
  rows <- DBI::dbReadTable(con, DBI::Id(schema = "staging", table = "pep_intercensal_population"))
  rows$geography <- sub("^\\.", "", rows$source_geography)
  regions <- c("Northeast", "Midwest", "South", "West")
  geography_levels <- c(
    "United States" = "nation", setNames(rep("region", 4), regions),
    setNames(rep("state", 51), c(state.name, "District of Columbia")),
    "Puerto Rico" = "territory"
  )
  rows$geo_level <- unname(geography_levels[rows$geography])
  measure_types <- c(
    "April 1, 2010 Estimates Base" = "estimates_base",
    "Population Estimate (as of July 1)" = "intercensal_estimate",
    "April 1, 2020 Census" = "census_count"
  )
  rows$observation_type <- unname(measure_types[rows$source_measure])

  # Require the full published geography-by-date grid, with one positive
  # whole-person total per cell and the correct type for each benchmark.
  expected_dates <- c("2010-04-01", paste0(2010:2019, "-07-01"), "2020-04-01")
  expected_types <- setNames(rep(unname(measure_types), c(1, 10, 1)), expected_dates)
  stopifnot(
    nrow(rows) == length(geography_levels) * length(expected_dates),
    !anyNA(rows),
    anyDuplicated(rows[c("geography", "observation_date")]) == 0L,
    identical(rows$observation_type, unname(expected_types[as.character(rows$observation_date)])),
    all(is.finite(rows$population) & rows$population > 0 &
          rows$population <= .Machine$integer.max & rows$population == floor(rows$population))
  )
  rows$population <- as.integer(rows$population)
  silver <- rows[c(
    "geo_level", "geography", "observation_date", "observation_type", "population",
    "source_file", "source_url", "source_sheet", "source_row"
  )]
  DBI::dbExecute(con, "CREATE SCHEMA IF NOT EXISTS silver")
  DBI::dbWriteTable(con, DBI::Id(schema = "silver", table = "pep_intercensal_population"),
                    silver, overwrite = TRUE)
  DBI::dbExecute(con, paste(
    "ALTER TABLE silver.pep_intercensal_population",
    "ADD PRIMARY KEY (geography, observation_date)"
  ))
}

con <- DBI::dbConnect(duckdb::duckdb(), dbdir = db_path)
tryCatch(
  DBI::dbWithTransaction(con, build_intercensal_population(con)),
  finally = DBI::dbDisconnect(con, shutdown = TRUE)
)
