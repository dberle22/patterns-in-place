---
id: PIP-82
title: >-
  Foundations: restore the local warehouse and the panel's Python environment
  (uv)
status: Done
assignee:
  - '@dan'
created_date: '2026-12-20T12:52:14Z'
updated_date: '2026-12-21T00:38:40Z'
labels:
  - foundations
dependencies: []
priority: high
type: chore
ordinal: 86000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
On 2026-12-20 the machine had no Foundations DuckDB, no Python environments and no .Renviron. The warehouse is back. This task covers what the panel v2 build (pip-23) needs: the warehouse and a reproducible Python environment for public-cbsa-panel, set up with uv as the Python environments decision record says. Other areas move to uv when their work resumes. .Renviron and the raw-data folders are a separate task, because v2 does not need them.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 patterns_in_place.duckdb is at foundations/etl/data/duckdb/ and opens, with gold.economics_industry_wide and gold.affordability_wide present
- [x] #2 public-cbsa-panel has a pyproject.toml and a committed uv.lock covering the release builder and the verifier
- [x] #3 With uv run, the verifier passes on the downloaded v2026.1 files, and build_release.py builds a candidate from the restored warehouse that matches v2026.1
- [x] #4 The root README and public-cbsa-panel/BUILD.md give the uv setup command for the panel
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. public-cbsa-panel/pyproject.toml (no package, Python 3.12, duckdb>=1.4.1 since the warehouse was written by DuckDB 1.4.1, pyarrow, pyyaml) and a committed uv.lock. The public verifier (dberle22/metro_micro_panel scripts/verify_release.py) needs only duckdb, so the same environment covers it.
2. Blocker found: build_release.py reads audit/public_column_lineage.csv, but the root .gitignore ignores *.csv, so the file was never committed and was lost with the old machine. Rebuild it from the published v2026.1 manifest.json (it records private_source, source_vintage and observed_coverage for every column, which are the only fields the builder reads), and un-ignore it so it is committed.
3. Download v2026.1 (Zenodo 23020706) to scratch; uv run the verifier on it.
4. uv run build_release.py from the warehouse into a scratch candidate; compare manifest schema, row counts and every cell with v2026.1 (hashes can differ because of generated_at and Parquet writer metadata).
5. Update root README Python section and BUILD.md / README with uv sync and uv run commands.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-20: Warehouse restored. Dan copied it from the old machine (file dated 2026-11-02, 20 GB); moved into foundations/etl/data/duckdb/. It opens read-only with 22 Gold tables. gold.economics_industry_wide and gold.affordability_wide have 12,085 CBSA rows, 935 CBSAs, 2012-2024, and match published v2026.1 on every row (Española 2018 is NaN in both, so pip-23.1 starts in Gold, not the release builder). All 13 pct_acs_ind_* shares are present.
Still open: .Renviron (foundations/etl/.Renviron.example lists DB_PATH, OLD_DB_PATH, DATA, DATA_DEMO_RAW, DATA_RAW, plus optional BEA_KEY, CENSUS_API_KEY, BLS_KEY). The v2 build does not need it; the R ETL and the v3 source pulls do. The DATA* raw-data folders must also come from the old machine.
Python: no lockfiles exist, only unpinned requirements.txt files, so the lost venvs could not be rebuilt exactly. uv with a committed lockfile per area is proposed; awaiting Dan.

2026-12-20 (Claude): public-cbsa-panel/pyproject.toml + uv.lock (Python 3.12; duckdb 2.0.1, pyarrow 26.0.1, pyyaml 6.0.5). Lower bound duckdb>=1.4.1 because the warehouse header says v1.4.1; duckdb 2.0 opens it read-only and leaves the header unchanged.
Recovered audit/public_column_lineage.csv: never committed (root .gitignore *.csv), rebuilt from the published v2026.1 manifest.json; .gitignore now un-ignores that one file.
Verification: the 4 unit tests pass; the public verifier passes on the Zenodo 23020706 download (all 7 md5s match Zenodo); a candidate built from the warehouse passes the verifier and the builder's --prior-manifest guard with no coverage change, and matches v2026.1 on every cell of all 3 tables (NaN-aware), with an identical manifest apart from generated_at and hashes, and a byte-identical coverage_report.md. Parquet bytes differ only from the newer pyarrow writer.
build_release.py now queries through connection.sql() to avoid the duckdb 2.0 extra-copy warning; output unchanged.

2026-12-20 (Claude, after code review): duckdb is now pinned >=1.4.1,<2 and locked at 1.5.6, replacing 2.0.1. A bundle written by duckdb 2.0.1 cannot be opened by DuckDB 1.x (tested: 1.1.3 fails with storage version 999), and v2026.1 was written by 1.4.4. build_release.py also writes the bundle with storage_compatibility_version v1.0.0; DuckDB 1.1.3 opens the v2026.2 candidate bundle. Re-proved under the new lock: the pip-82 commit's code rebuilds v2026.1 from the warehouse with 0 cell differences, a byte-identical coverage report and a passing verifier.

2026-12-20: Dan reviewed the v2026.2 candidate (coverage report, manifest, data, share-sum check) and approved.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
The panel now has a reproducible uv environment (pyproject.toml + committed uv.lock, Python 3.12) covering the release builder and the public verifier. Setup is `uv sync --project public-cbsa-panel`, documented in BUILD.md, the panel README and the root README.
The builder's required lineage ledger had never been committed (root .gitignore ignored *.csv) and was missing; it is rebuilt from the published v2026.1 manifest and now committed.
Proof: the verifier passes on the v2026.1 download, and a warehouse-built candidate matches v2026.1 on every cell, manifest field and coverage-report line. Left In Progress until Dan reviews the PR.
<!-- SECTION:FINAL_SUMMARY:END -->
