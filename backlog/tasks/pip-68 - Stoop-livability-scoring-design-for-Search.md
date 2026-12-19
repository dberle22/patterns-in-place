---
id: PIP-68
title: 'Stoop: livability scoring design for Search'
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
priority: low
type: task
project: Stoop
ordinal: 71000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Stoop Search answers 'would I like living here?', and its scoring has to be written down and checked against known neighborhoods before any app work (Sprint 2). Design only.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A one-page design doc covers inputs, weights and output shape (score, ranked list or per-dimension signal)
- [ ] #2 Gate: Dan has defined good transit as a formula (for example stations within 0.5 miles, or distinct lines)
- [ ] #3 Gate: Dan has defined good school access as a formula (nearest school, average within a mile, which grades)
- [ ] #4 Scores for about five known neighborhoods (such as Park Slope, Astoria, Mott Haven) match common understanding
- [ ] #5 Gate: Dan has signed off on the design
<!-- AC:END -->
