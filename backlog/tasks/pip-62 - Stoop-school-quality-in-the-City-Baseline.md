---
id: PIP-62
title: 'Stoop: school quality in the City Baseline'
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
ordinal: 65000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Stoop Search needs a school quality signal; the City Baseline has school locations but no quality (Sprint 1).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The NYC DOE dataset (School Quality Reports or Progress Reports) is chosen with its source URL and field contract
- [ ] #2 Gate: Dan has approved the contract and the grain: school points with a score, or an NTA aggregate
- [ ] #3 School quality is ingested, as a score on public_school rows in dim_public_poi or a separate dim_school_quality table
- [ ] #4 docs/data_model.md and the DDL cover any schema additions
- [ ] #5 Gate: Dan has reviewed school quality data in the QA app
<!-- AC:END -->
