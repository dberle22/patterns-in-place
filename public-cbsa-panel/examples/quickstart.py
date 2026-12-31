"""Print a small affordability query from a downloaded release directory.

Needs Python 3 with the duckdb and pandas packages:
    pip install duckdb pandas
Usage:
    python quickstart.py path/to/release-directory
"""

import sys
from pathlib import Path

import duckdb


if len(sys.argv) != 2:
    raise SystemExit("Usage: python quickstart.py <release-directory>")

parquet_path = Path(sys.argv[1]) / "affordability_wide.parquet"
connection = duckdb.connect()
result = connection.execute(
    """
    SELECT geo_name, annualized_median_rent, rent_to_income
    FROM read_parquet(?)
    WHERE year = 2024
    ORDER BY rent_to_income DESC
    LIMIT 10
    """,
    [str(parquet_path)],
).fetchdf()
print(result.to_string(index=False))
