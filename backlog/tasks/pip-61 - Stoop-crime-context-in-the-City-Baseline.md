---
id: PIP-61
title: 'Stoop: crime context in the City Baseline'
status: To Do
assignee: []
created_date: '2026-12-15T11:38:37Z'
labels:
  - stoop
  - paused
milestone: m-8
dependencies:
  - PIP-60
documentation:
  - stoop/docs/planning/current_backlog.md
priority: low
type: task
project: Stoop
ordinal: 64000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Stoop Search needs crime context per neighborhood, and the City Baseline has none (Sprint 1). Whether crime is a point layer or an NTA-level aggregate decides where the ingestion module lives.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The NYC Open Data crime dataset is chosen (NYPD Complaint Data or Shooting Incident Data) with its API endpoint and field contract
- [ ] #2 Gate: Dan has approved the field contract
- [ ] #3 A crime ingestion module exists, under public_poi/sources/ or a new neighborhood_context/ package
- [ ] #4 Crime is written to a new gold table or as an NTA crime rate in fct_nta_features, with docs/data_model.md and the DDL updated
- [ ] #5 The QA app shows crime coverage
- [ ] #6 Gate: Dan has reviewed crime data quality in the QA app
<!-- AC:END -->
