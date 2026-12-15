---
id: PIP-10
title: POI filter review before the first cross-market POI comparison
status: To Do
assignee: []
created_date: '2026-12-15T00:13:17Z'
updated_date: '2026-12-15T00:24:32Z'
labels:
  - mdd-program
dependencies: []
documentation:
  - metro-deep-dive-program/issues/ny_state/NY_STATEWIDE_DATA_BUILD_PLAN.md
  - metro-deep-dive-program/issues/ny_state/upstate_downstate_repo_context.md
priority: medium
type: spike
project: NY Series
ordinal: 14000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Every POI record is published, and raw counts overstate some markets, most of all Rochester, Corning and the non-CBSA counties. A candidate filter (confidence >= 0.3) exists but is not applied. This must be settled before any piece compares POI counts across markets.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The candidate filter is tested against known places
- [ ] #2 Its threshold and its closed-record and unmapped conditions are decided
- [ ] #3 Where it lives (a shared view or each query) is decided and implemented
- [ ] #4 Internal Structure, other POI queries and Albany Part 1's posted POI counts are checked against it
- [ ] #5 The open issues row in the repo context is removed
<!-- AC:END -->
