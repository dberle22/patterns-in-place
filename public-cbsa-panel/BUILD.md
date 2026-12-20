# Release build

`scripts/build_release.py` is the complete private-monorepo release builder. It has no package
or helper-module layer: the command-line entry point and the documented build functions live in
the same file. Its only runtime dependencies are Python, DuckDB, PyArrow, and PyYAML.

## Setup

The panel has its own uv environment: `pyproject.toml` declares the dependencies and the
committed `uv.lock` pins their exact versions (Python 3.12). From the monorepo root:

```sh
uv sync --project public-cbsa-panel
```

This creates the gitignored `public-cbsa-panel/.venv`. Every command below runs through
`uv run --project public-cbsa-panel`, which keeps the environment in step with the lockfile.
To change a dependency, edit `pyproject.toml`, run `uv lock --project public-cbsa-panel`, and
commit both files.

## Inputs

- A private Foundations DuckDB supplied with `--db`.
- `config/tables.yml`, the frozen public allowlist and validation contract.
- `audit/public_column_lineage.csv`, the field-level provenance record. It is committed through
  an exception to the root `.gitignore` rule for `*.csv`.
- A new output directory supplied with `--output`.

The input database remains read-only throughout the build. Its local path is deliberately
omitted from `manifest.json`.

## What the script does

1. Reads the YAML contract and checks that the requested version matches it.
2. Reads the county-to-CBSA crosswalk from its governed Silver and Gold geography tables.
   It retains the established primary-state rule from `gold.dim_geo` rather than rebuilding that
   multi-state logic in the public project.
3. Reads each fact table with an explicit `SELECT` generated from the allowlist. It cannot export
   an undeclared Gold column.
4. Applies the contract's `null_exceptions`: it sets exactly the named cells to NULL, and fails if
   an exception matches no row or a named cell now holds a real value.
5. Validates the in-memory candidate: ordered schema, keys, null thresholds (exception cells
   excluded), no NaN or infinite value in any numeric field, `share_families` (shares sum to 1
   and their squares to the HHI), CBSA geography, 935-CBSA crosswalk universe, lineage rows, and
   excluded-source boundary.
6. If a previous manifest is supplied, compares schemas and row counts before creating the output
   directory. A difference requires `--allow-coverage-change`.
7. Writes three ZSTD Parquet files, a bundled DuckDB containing the three tables and `_manifest`,
   `manifest.json` with hashes, provenance and the documented null exceptions, and
   `coverage_report.md` for human review, which lists the exceptions first.

The inline comments in the script explain the business rule or safety reason for each
non-obvious block. The implementation uses DuckDB for source queries and the portable bundled
database, PyArrow for standard ZSTD Parquet, YAML for the human-reviewed contract, and Python's
standard library for argument parsing, hashing, manifests, and validation bookkeeping.

## Run

```sh
uv run --project public-cbsa-panel python public-cbsa-panel/scripts/build_release.py \
  --db foundations/etl/data/duckdb/patterns_in_place.duckdb \
  --output public-cbsa-panel/output/v2026.2 \
  --version v2026.2 \
  --prior-manifest <v2026.1-download>/manifest.json \
  --allow-coverage-change
```

`--version` must match `config/tables.yml`. `--allow-coverage-change` acknowledges v2026.2's
reviewed schema change (nine added columns) against the v2026.1 manifest.

Run this from the monorepo root. If you prefer an environment variable, export
`PIP_FOUNDATIONS_DUCKDB` in your shell first; the Python builder does not read R's `.Renviron`.

For a refresh, add `--prior-manifest <path>`. If the reviewed schema or row-count change is
intentional, add `--allow-coverage-change` as an explicit acknowledgement.

## Verify

The public artifact verifier, `scripts/verify_release.py`, lives in the public repository
(`dberle22/metro_micro_panel`), not here. It needs only DuckDB, so this environment runs it.
Fetch it into a scratch folder outside the repo, then run it on a release directory:

```sh
mkdir -p "$SCRATCH/verifier"
gh api repos/dberle22/metro_micro_panel/contents/scripts/verify_release.py --jq .content \
  | base64 -d > "$SCRATCH/verifier/verify_release.py"
uv run --project public-cbsa-panel python -I "$SCRATCH/verifier/verify_release.py" --release-dir <release-dir>
```

The published files for comparison come from the Zenodo record (v2026.1: record 23020706).
The bundled DuckDB is written in DuckDB's v1.0.0 storage format, so any DuckDB 1.x can open it.

Run it on every candidate before review, and on a fresh download of the prior version.

## Test

```sh
uv run --project public-cbsa-panel python -m unittest public-cbsa-panel/tests/test_release_validation.py
```
