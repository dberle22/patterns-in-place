---
id: PIP-51
title: Drop the legacy state tract staging tables
status: To Do
assignee: []
created_date: '2026-12-15T01:49:13Z'
labels:
  - foundations
dependencies: []
documentation:
  - foundations/ROADMAP.md
priority: low
type: chore
project: Foundations
ordinal: 55000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Staging has 44 *_tract_fl/ga/nc/sc tables across 11 ACS families, superseded by the all-states *_tract tables. The acs_labor set still has the pre-fix B23025 mapping, so leaving them around invites a wrong read (found 2026-10-23).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Nothing reads the 44 tables (confirmed by search and a query log check)
- [ ] #2 Their write blocks are removed from each get_<source>.R
- [ ] #3 The tables are dropped
- [ ] #4 Staging dictionary entries (coverage matrix and the legacy compatibility notes) are updated
<!-- AC:END -->
