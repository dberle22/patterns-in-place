---
id: PIP-82
title: 'Foundations: restore the local warehouse and Python environments'
status: In Progress
assignee:
  - '@dan'
created_date: '2026-12-20T12:52:14Z'
updated_date: '2026-12-20T13:01:29Z'
labels:
  - foundations
dependencies: []
priority: high
type: chore
ordinal: 86000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
On 2026-12-20 the machine had no Foundations DuckDB at foundations/etl/data/duckdb/patterns_in_place.duckdb, no .venv-marimo, .venv312 or area-explorer/.venv, and no .Renviron. Every warehouse-backed build is blocked until they're back, including the panel v2 build (pip-23), NY and Chart a Day. Dan is migrating the existing DuckDB file rather than rebuilding it from source.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 patterns_in_place.duckdb is at foundations/etl/data/duckdb/ and opens, with gold.economics_industry_wide and gold.affordability_wide present
- [ ] #2 DB_PATH is set in .Renviron and PIP_FOUNDATIONS_DUCKDB in the shell, as the root README describes
- [ ] #3 The Python environments in the root README exist again with their pinned libraries
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-20: Warehouse restored. Dan copied it from the old machine (file dated 2026-11-02, 20 GB); moved into foundations/etl/data/duckdb/. It opens read-only with 22 Gold tables. gold.economics_industry_wide and gold.affordability_wide have 12,085 CBSA rows, 935 CBSAs, 2012-2024, and match published v2026.1 on every row (Española 2018 is NaN in both, so pip-23.1 starts in Gold, not the release builder). All 13 pct_acs_ind_* shares are present.
Still open: .Renviron (foundations/etl/.Renviron.example lists DB_PATH, OLD_DB_PATH, DATA, DATA_DEMO_RAW, DATA_RAW, plus optional BEA_KEY, CENSUS_API_KEY, BLS_KEY). The v2 build does not need it; the R ETL and the v3 source pulls do. The DATA* raw-data folders must also come from the old machine.
Python: no lockfiles exist, only unpinned requirements.txt files, so the lost venvs could not be rebuilt exactly. uv with a committed lockfile per area is proposed; awaiting Dan.
<!-- SECTION:NOTES:END -->
