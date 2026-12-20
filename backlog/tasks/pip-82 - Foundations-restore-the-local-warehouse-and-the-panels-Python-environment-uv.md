---
id: PIP-82
title: >-
  Foundations: restore the local warehouse and the panel's Python environment
  (uv)
status: In Progress
assignee:
  - '@dan'
created_date: '2026-12-20T12:52:14Z'
updated_date: '2026-12-20T13:09:17Z'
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
- [ ] #2 public-cbsa-panel has a pyproject.toml and a committed uv.lock covering the release builder and the verifier
- [ ] #3 With uv run, the verifier passes on the downloaded v2026.1 files, and build_release.py builds a candidate from the restored warehouse that matches v2026.1
- [ ] #4 The root README and public-cbsa-panel/BUILD.md give the uv setup command for the panel
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-20: Warehouse restored. Dan copied it from the old machine (file dated 2026-11-02, 20 GB); moved into foundations/etl/data/duckdb/. It opens read-only with 22 Gold tables. gold.economics_industry_wide and gold.affordability_wide have 12,085 CBSA rows, 935 CBSAs, 2012-2024, and match published v2026.1 on every row (Española 2018 is NaN in both, so pip-23.1 starts in Gold, not the release builder). All 13 pct_acs_ind_* shares are present.
Still open: .Renviron (foundations/etl/.Renviron.example lists DB_PATH, OLD_DB_PATH, DATA, DATA_DEMO_RAW, DATA_RAW, plus optional BEA_KEY, CENSUS_API_KEY, BLS_KEY). The v2 build does not need it; the R ETL and the v3 source pulls do. The DATA* raw-data folders must also come from the old machine.
Python: no lockfiles exist, only unpinned requirements.txt files, so the lost venvs could not be rebuilt exactly. uv with a committed lockfile per area is proposed; awaiting Dan.
<!-- SECTION:NOTES:END -->
