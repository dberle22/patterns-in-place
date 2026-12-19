---
id: PIP-4.1
title: 'Growth ranking: scope and spec the foundations ingest (plan Epic 4a)'
status: To Do
assignee: []
created_date: '2026-12-15T00:13:15Z'
updated_date: '2026-12-15T00:24:34Z'
labels:
  - mdd-program
  - foundations
milestone: m-0
dependencies: []
documentation:
  - >-
    metro-deep-dive-program/issues/ny_state/rankings_and_analyses/growth/GROWTH_VISUALS_BUILD_PLAN.md
parent_task_id: PIP-4
priority: high
type: docs
project: NY Series
ordinal: 5000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The scope for the PEP, IRS and ACS 1 year ingest needs a foundations spec Dan approves before any code runs.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Census PEP county alldata files are confirmed for V2020 (2010 to 2020) and the latest vintage (2020 on), including whether V2025 is published
- [ ] #2 A foundations spec (foundations/etl/PEP_COMPONENTS_SPEC.md or similar) covers tables, grain (county by year by component), keys, the 2020 seam and checks
- [ ] #3 The epic is added to foundations/ROADMAP.md
- [ ] #4 Gate: Dan has approved the spec
<!-- AC:END -->
