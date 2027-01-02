# Land the Census workbook's published population cells. Keep the leading
# dots from Excel and the published measure labels for the Silver build.
source(file.path("foundations", "etl", "R", "generic_functions.R"))
if (!nzchar(Sys.getenv("DB_PATH")) && file.exists(".Renviron")) readRenviron(".Renviron")
db_path <- get_env_path("DB_PATH")
if (is.na(db_path)) stop("Set DB_PATH before staging intercensal population.")

sheet <- "NST-EST2020INT-POP"
source_file <- "nst-est2020int-pop.xlsx"
source_url <- paste0(
  "https://www2.census.gov/programs-surveys/popest/tables/",
  "2010-2020/intercensal/national/", source_file
)
raw_dir <- Sys.getenv("PEP_RAW_DIR", unset = tempdir())
dir.create(raw_dir, recursive = TRUE, showWarnings = FALSE)
workbook <- file.path(raw_dir, source_file)
if (!file.exists(workbook)) {
  download_path <- tempfile(tmpdir = raw_dir)
  tryCatch({
    status <- utils::download.file(source_url, download_path, mode = "wb")
    if (status != 0L || !file.rename(download_path, workbook)) {
      stop("Could not download ", source_file)
    }
  }, finally = unlink(download_path))
}

# Read both header rows. The first and last population columns are April
# benchmarks, while the merged middle heading applies to ten July estimates.
headers <- readxl::read_xlsx(workbook, sheet = sheet, range = "A3:M4",
                             col_names = FALSE, col_types = "text", .name_repair = "minimal")
april_base <- "April 1, 2010 Estimates Base"
july_estimate <- "Population Estimate (as of July 1)"
april_count <- "April 1, 2020 Census"
stopifnot(
  identical(unlist(headers[1, c(1, 2, 3, 13)], use.names = FALSE),
            c("Geographic Area", april_base, july_estimate, april_count)),
  identical(unlist(headers[2, 3:12], use.names = FALSE), as.character(2010:2019))
)
dates <- as.Date(c("2010-04-01", paste0(2010:2019, "-07-01"), "2020-04-01"))
labels <- c(april_base, rep(july_estimate, 10), april_count)

# The published data rectangle includes a blank row above Puerto Rico.
# Title, disclosure notes and the citation sit outside the data rectangle.
raw <- readxl::read_xlsx(workbook, sheet = sheet, range = "A5:M62",
                         col_names = FALSE, col_types = c("text", rep("numeric", 12)),
                         .name_repair = "minimal")
has_label <- !is.na(raw[[1L]])
stage <- do.call(rbind, lapply(seq_along(dates), function(i) {
  data.frame(
    source_file = source_file, source_url = source_url, source_sheet = sheet,
    source_row = which(has_label) + 4L, source_geography = raw[[1L]][has_label],
    observation_date = dates[i], source_measure = labels[i],
    population = raw[[i + 1L]][has_label]
  )
}))

con <- DBI::dbConnect(duckdb::duckdb(), dbdir = db_path)
tryCatch(
  DBI::dbWithTransaction(con, {
    DBI::dbExecute(con, "CREATE SCHEMA IF NOT EXISTS staging")
    DBI::dbWriteTable(con, DBI::Id(schema = "staging", table = "pep_intercensal_population"),
                      stage, overwrite = TRUE)
  }),
  finally = DBI::dbDisconnect(con, shutdown = TRUE)
)
