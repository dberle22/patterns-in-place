---
id: PIP-27
title: 'Time-Series engine: expand the core KPI panel and freeze the contract'
status: To Do
assignee: []
created_date: '2026-12-15T00:28:24Z'
labels:
  - mdd-program
milestone: m-4
dependencies:
  - PIP-26
documentation:
  - >-
    metro-deep-dive-program/analyses/position/trajectory/POSITION_TRAJECTORY_SPEC.md
  - metro-deep-dive-program/engines/time_series/TIME_SERIES_ENGINE_BUILD_PLAN.md
priority: low
type: feature
project: Intelligence
ordinal: 31000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Trajectory frame labels aren't publication-ready until the audited core KPI panel is expanded and the engine contract is frozen (Trajectory spec, engine gates carried forward). Downstream issues can't cite trajectory labels before then.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The audited core KPI panel in the Time-Series engine is expanded
- [ ] #2 Topic-balance, coverage and threshold review are rerun after expansion
- [ ] #3 The full engine contract is frozen and cataloged before downstream issue use
<!-- AC:END -->
