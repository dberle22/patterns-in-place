# Stage both Census PEP vintages so the two 2020 observations retain their
# original bases and intervals. Silver owns the interpretation of the seam.
source(file.path("foundations", "etl", "R", "generic_functions.R"))
if (file.exists(".Renviron")) readRenviron(".Renviron")
db_path <- get_env_path("DB_PATH")
if (is.na(db_path)) stop("Set DB_PATH to the warehouse file before staging PEP.")

raw_dir <- Sys.getenv("PEP_RAW_DIR", unset = tempdir())
dir.create(raw_dir, recursive = TRUE, showWarnings = FALSE)
census_root <- "https://www2.census.gov/programs-surveys/popest/datasets"
source_paths <- c(
  "2010-2020/counties/totals/co-est2020-alldata.csv",
  "2020-2025/counties/totals/co-est2025-alldata.csv"
)

stage_pep_vintage <- function(source_path, vintage, first_year) {
  source_file <- basename(source_path)
  raw_path <- file.path(raw_dir, source_file)
  if (!file.exists(raw_path)) {
    # Cache only complete downloads so an interrupted run can retry the file.
    download_path <- tempfile(tmpdir = raw_dir)
    on.exit(unlink(download_path), add = TRUE)
    status <- utils::download.file(
      paste(census_root, source_path, sep = "/"), download_path, mode = "wb"
    )
    if (status != 0L || !file.rename(download_path, raw_path)) {
      stop("Could not download ", source_file)
    }
  }

  # Preserve leading zeroes in the source identifiers and read labels using
  # the encoding of the published county files.
  raw <- utils::read.csv(
    raw_path, fileEncoding = "CP1252",
    colClasses = c(SUMLEV = "character", STATE = "character", COUNTY = "character")
  )
  measures <- c(
    population = "POPESTIMATE",
    population_change = if (vintage == 2020L) "NPOPCHG_" else "NPOPCHG",
    births = "BIRTHS", deaths = "DEATHS",
    natural_increase = if (vintage == 2020L) "NATURALINC" else "NATURALCHG",
    international_migration = "INTERNATIONALMIG", domestic_migration = "DOMESTICMIG",
    net_migration = "NETMIG", residual = "RESIDUAL"
  )
  base <- raw[, paste0("ESTIMATESBASE", first_year)]

  # The initial component interval opens in April. Every subsequent interval
  # runs between July estimates, with June 30 as the last included event day.
  annual <- lapply(seq.int(first_year, vintage), function(year) {
    first <- year == first_year
    values <- raw[, paste0(measures, year)]
    names(values) <- names(measures)
    data.frame(
      vintage = vintage, source_file = source_file, year = year,
      sumlev = raw$SUMLEV, state_fips = raw$STATE, county_fips = raw$COUNTY,
      state_name = raw$STNAME, county_name = raw$CTYNAME,
      period_start = as.Date(if (first) sprintf("%d-04-01", year) else sprintf("%d-07-01", year - 1L)),
      period_end = as.Date(sprintf("%d-07-01", year)),
      april_estimates_base = if (first) base else NA_integer_,
      values
    )
  })
  do.call(rbind, annual)
}

stage <- rbind(
  stage_pep_vintage(source_paths[1L], 2020L, 2010L),
  stage_pep_vintage(source_paths[2L], 2025L, 2020L)
)

# Finish reading both files before opening the warehouse. Replace this table
# in one transaction so a failed refresh leaves the last successful load.
con <- DBI::dbConnect(duckdb::duckdb(), dbdir = db_path)
tryCatch(
  DBI::dbWithTransaction(con, {
    DBI::dbExecute(con, "CREATE SCHEMA IF NOT EXISTS staging")
    DBI::dbWriteTable(con, DBI::Id(schema = "staging", table = "pep_components"), stage, overwrite = TRUE)
  }),
  finally = DBI::dbDisconnect(con, shutdown = TRUE)
)
