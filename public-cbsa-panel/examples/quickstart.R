# Print a small affordability query from a downloaded release directory.
# Needs the DBI and duckdb packages: install.packages(c("DBI", "duckdb"))
# Usage: Rscript quickstart.R path/to/release-directory
arguments <- commandArgs(trailingOnly = TRUE)
if (length(arguments) != 1) {
  stop("Usage: Rscript quickstart.R <release-directory>")
}

parquet_path <- file.path(arguments[[1]], "affordability_wide.parquet")
connection <- DBI::dbConnect(duckdb::duckdb())
on.exit(DBI::dbDisconnect(connection, shutdown = TRUE), add = TRUE)

query <- paste(
  "SELECT geo_name, annualized_median_rent, rent_to_income",
  "FROM read_parquet(?)",
  "WHERE year = 2024 ORDER BY rent_to_income DESC LIMIT 10"
)
print(DBI::dbGetQuery(connection, query, params = list(parquet_path)))
