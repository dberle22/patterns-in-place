---
id: PIP-4
title: >-
  Growth ranking: foundations ingest of PEP, IRS totals, ACS 1 year and MOEs
  (plan Epic 4)
status: To Do
assignee: []
created_date: '2026-12-15T00:13:15Z'
updated_date: '2026-12-15T00:24:33Z'
labels:
  - mdd-program
  - foundations
milestone: m-0
dependencies: []
documentation:
  - >-
    metro-deep-dive-program/issues/ny_state/rankings_and_analyses/growth/GROWTH_VISUALS_BUILD_PLAN.md
  - foundations/ROADMAP.md
priority: high
type: feature
project: NY Series
ordinal: 4000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The warehouse has no components of change, no IRS county totals and no margins of error (plan findings 10 and 11), and QS4 needs all three. Dan decided (2026-12-02) to bring them in as national foundations tables so later pieces (Where New Yorkers Go, Growing Toward Harm?) can reuse them. Follows the foundations rules: one layer at a time, sequential DuckDB writes, a pipeline_manifest.yml entry and a data dictionary page per source. Can start now, in parallel with Epic 1. Subtasks hold the steps.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 All four subtasks (spec, PEP components, IRS county totals, ACS 1 year and MOEs) are Done
- [ ] #2 Open decisions 7 (IRS totals in this epic), 9 (PEP vintage and window) and 10 (ACS 1 year scope) are settled and recorded in the plan's Locked decisions
<!-- AC:END -->
