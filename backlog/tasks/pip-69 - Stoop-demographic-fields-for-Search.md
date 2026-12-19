---
id: PIP-69
title: 'Stoop: demographic fields for Search'
status: To Do
assignee: []
created_date: '2026-12-15T11:38:39Z'
labels:
  - stoop
  - paused
milestone: m-10
dependencies:
  - PIP-60
documentation:
  - stoop/docs/planning/current_backlog.md
  - stoop/docs/planning/workstreams.md
priority: low
type: task
project: Stoop
ordinal: 72000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Search needs renter share, vacancy, density and transit commute share, and the WS4 review asked for population and three-year growth in the metric picker.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The ACS variables for renter-occupied share, vacancy rate, population density, transit commute share, population and population_growth_3yr are identified, with whether the shared warehouse already has them
- [ ] #2 Gate: Dan has approved the metrics
- [ ] #3 The metrics are in fct_tract_features and fct_nta_features, the DDL, the pipeline and the QA checks
<!-- AC:END -->
