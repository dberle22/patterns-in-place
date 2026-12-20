---
id: PIP-82
title: 'Foundations: restore the local warehouse and Python environments'
status: To Do
assignee:
  - '@dan'
created_date: '2026-12-20T12:52:14Z'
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
- [ ] #1 patterns_in_place.duckdb is at foundations/etl/data/duckdb/ and opens, with gold.economics_industry_wide and gold.affordability_wide present
- [ ] #2 DB_PATH is set in .Renviron and PIP_FOUNDATIONS_DUCKDB in the shell, as the root README describes
- [ ] #3 The Python environments in the root README exist again with their pinned libraries
<!-- AC:END -->
