# Land the IRS summary rows before any county-pair filtering. The summary
# bucket lives on the other end of the county in each directional file.
source(file.path("foundations", "etl", "R", "generic_functions.R"))
if (file.exists(".Renviron")) readRenviron(".Renviron")
db_path <- get_env_path("DB_PATH")
if (is.na(db_path)) stop("Set DB_PATH before staging IRS county totals.")

raw_dir <- Sys.getenv("IRS_COUNTY_TOTALS_RAW_DIR", unset = tempdir())
dir.create(raw_dir, recursive = TRUE, showWarnings = FALSE)

read_county_totals <- function(dest_year, direction) {
  origin_year <- dest_year - 1L
  file_years <- sprintf("%02d%02d", origin_year %% 100L, dest_year %% 100L)
  source_file <- paste0("county", direction, "flow", file_years, ".csv")
  raw_path <- file.path(raw_dir, source_file)
  if (!file.exists(raw_path)) {
    download_path <- tempfile(tmpdir = raw_dir)
    on.exit(unlink(download_path), add = TRUE)
    status <- utils::download.file(
      paste0("https://www.irs.gov/pub/irs-soi/", source_file), download_path, mode = "wb"
    )
    if (status != 0L || !file.rename(download_path, raw_path)) stop("Could not download ", source_file)
  }

  # The 2023–2024 files switch to UTF-8 and mark it with a byte-order mark.
  has_bom <- identical(readBin(raw_path, "raw", n = 3L), as.raw(c(239, 187, 191)))
  raw <- utils::read.csv(raw_path, fileEncoding = if (has_bom) "UTF-8-BOM" else "CP1252")
  names(raw) <- tolower(trimws(names(raw)))
  anchor <- if (direction == "in") "y2_" else "y1_"
  other <- if (direction == "in") "y1_" else "y2_"
  labels <- trimws(raw[, paste0(other, "countyname")])
  bucket_labels <- c(us = "US", same_state = "Same State", different_state = "Different State")
  bucket_codes <- c(us = 0L, same_state = 1L, different_state = 3L)
  bucket <- names(bucket_labels)[match(sub("^.*Total Migration-", "", labels), bucket_labels)]
  state <- raw[, paste0(anchor, "statefips")]
  county <- raw[, paste0(anchor, "countyfips")]
  selected <- which(grepl("Total Migration-", labels, fixed = TRUE) & !is.na(bucket) &
                      state %in% 1:56 & county %in% 1:999)
  other_state <- raw[selected, paste0(other, "statefips")]
  other_county <- raw[selected, paste0(other, "countyfips")]
  if (length(selected) == 0L || !isTRUE(all(other_state == 97L & other_county == bucket_codes[bucket[selected]]))) {
    stop("IRS summary labels do not match the published county codes in ", source_file)
  }

  # Keep provider counts and disclosure sentinels intact. Older publications
  # may include a state summary (county 000) with a similar migration label.
  data.frame(
    county_geoid = sprintf("%02d%03d", state[selected], county[selected]),
    origin_year = origin_year, dest_year = dest_year, direction = direction,
    bucket = bucket[selected], summary_state_code = other_state,
    summary_county_code = other_county, summary_label = labels[selected],
    n1 = raw[selected, "n1"], n2 = raw[selected, "n2"], agi = raw[selected, "agi"], source_file = source_file
  )
}

files <- lapply(2012:2024, function(year) {
  rbind(read_county_totals(year, "in"), read_county_totals(year, "out"))
})
county_totals <- do.call(rbind, files)

con <- DBI::dbConnect(duckdb::duckdb(), dbdir = db_path)
tryCatch(
  DBI::dbWithTransaction(con, {
    DBI::dbExecute(con, "CREATE SCHEMA IF NOT EXISTS staging")
    DBI::dbWriteTable(con, DBI::Id(schema = "staging", table = "irs_county_totals"), county_totals, overwrite = TRUE)
  }),
  finally = DBI::dbDisconnect(con, shutdown = TRUE)
)
