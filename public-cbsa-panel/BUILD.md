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
  --output public-cbsa-panel/output/v2026.2-candidate \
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

## Release workflow and approval

Every new version goes through these steps, in order. Zenodo versions are immutable: a published
version's files are never edited, replaced or deleted. A correction is a new version.

Version names follow `vYYYY.N`: YYYY is the year the version is published on Zenodo, and N counts
that year's versions from 1. A candidate built as `v2026.2` that is not published until January
2027 is rebuilt as `v2027.1`.

1. **Get the prior version.** Download all of its files from its Zenodo record into a folder
   outside the repo, and run the verifier on it (see [Verify](#verify)).
2. **Build the candidate** with `release.status: candidate_pending_review` in
   `config/tables.yml`, into `output/<version>-candidate`, passing the prior manifest
   (see [Run](#run)).
3. **Verify the candidate** with the public verifier.
4. **Compare it with the prior version:**

   ```sh
   uv run --project public-cbsa-panel python public-cbsa-panel/scripts/compare_releases.py \
     --prior <prior-download> \
     --candidate public-cbsa-panel/output/<version>-candidate \
     --report public-cbsa-panel/output/<version>-vs-<prior-version>.md
   ```

   The report covers tables, added, removed and moved columns, type and source-vintage changes,
   documented null exceptions, per-column non-null counts overall and by year, and a count of
   cells whose value changed in columns both versions publish, split into cells inside and
   outside documented exception rows.
5. **Human review and approval (Dan).** Dan reads the `CHANGELOG.md` entry, the candidate's
   `coverage_report.md` and the comparison report. Approval is explicit and recorded twice: a
   comment on the release's Backlog task naming the candidate and its comparison, and a commit
   that sets `release.status: approved_for_publication`. Nothing is uploaded without both. If
   Dan asks for changes, rebuild the candidate and repeat steps 2 to 5.
6. **Prepare the record (Dan).** On Zenodo, open "New version" from the concept record and
   reserve the new version's DOI. Then update `CITATION.cff` (`version`, `doi`, `url`) and replace
   the CHANGELOG's "unreleased" heading with `## <version> — <YYYY-MM-DD>`, and commit both.
7. **Rebuild the approved version** into `output/<version>` (the directory name must be the
   version), then copy `CITATION.cff` into it. Its Parquet files must be byte-identical to the
   reviewed candidate's; only the approval state in the manifest differs. The bundled DuckDB file
   is not byte-reproducible, so it is checked against its own manifest hash and `_manifest`.
8. **Run the pre-upload guard** on the exact directory to upload:

   ```sh
   uv run --project public-cbsa-panel python public-cbsa-panel/scripts/check_release.py \
     --release-dir public-cbsa-panel/output/<version> \
     --version <version> --tag <version> \
     --prior-dir <prior-download> \
     --reviewed-candidate public-cbsa-panel/output/<version>-candidate
   ```

   It fails, listing every problem, unless the version, tag, directory name, `manifest.json`,
   the bundled `_manifest`, `config/tables.yml`, `CITATION.cff` and a dated CHANGELOG heading
   agree; the version follows the naming rule against the prior version and today's UTC date;
   the citation does not name the prior version's record; both the manifest and the contract say
   `approved_for_publication`; the directory holds exactly the expected seven files with
   matching hashes; and the tables are identical to the reviewed candidate.
9. **Upload and publish (Dan).** Upload the seven files to the Zenodo draft and publish. Then
   download the published files fresh, run the verifier on them, and create the GitHub
   companion release with the same tag in `dberle22/metro_micro_panel`.

## Test

```sh
uv run --project public-cbsa-panel python -m unittest \
  public-cbsa-panel/tests/test_release_validation.py public-cbsa-panel/tests/test_release_workflow.py
```
