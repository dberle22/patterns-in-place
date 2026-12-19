---
id: PIP-4.2
title: 'Growth ranking: PEP components of change into foundations (plan Epic 4b)'
status: To Do
assignee: []
created_date: '2026-12-15T00:13:15Z'
updated_date: '2026-12-15T00:24:34Z'
labels:
  - mdd-program
  - foundations
milestone: m-0
dependencies:
  - PIP-4.1
documentation:
  - >-
    metro-deep-dive-program/issues/ny_state/rankings_and_analyses/growth/GROWTH_VISUALS_BUILD_PLAN.md
parent_task_id: PIP-4
priority: high
type: feature
project: NY Series
ordinal: 6000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Census PEP components (births, deaths, domestic and international migration) are the real answer to what holds up New York's population totals (QS4, view 4b).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 foundations/etl/staging/get_pep_components.R downloads and keeps population, births, deaths, natural increase, international, domestic, net migration and residual by county and year
- [ ] #2 Staging is inspected: county count per year, Connecticut planning regions after 2020, NY State totals against the Census state file
- [ ] #3 Data review gate (R14): Dan has reviewed the staging check output
- [ ] #4 Silver table (long, keyed by county GEOID and year) and a Gold or mart rollup to 2023 CBSAs exist
- [ ] #5 Checks pass: components sum to population change within the residual, and the CBSA rollup matches county sums
<!-- AC:END -->
