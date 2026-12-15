---
id: PIP-57
title: Close out stale checklists in finished exploration build records
status: To Do
assignee: []
created_date: '2026-12-15T01:49:14Z'
labels:
  - exploration
dependencies: []
documentation:
  - exploration/README.md
  - exploration/place_intelligence/PI_BUILD_PLAN.md
  - exploration/intelligence_framework/docs/aqi_metric_swap_plan.md
  - exploration/intelligence_framework/phase_7_zone_methodology/PHASE7_PLAN.md
priority: low
type: docs
project: Intelligence
ordinal: 61000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Exploration folders are marked Done or Reference, but their plans still show open checkboxes: the Place Intelligence plan (complete 2026-07-31), the AQI swap comparison checklist (the swap itself is recorded as done in the Phase 8 docs) and Phase 7's market-time steps. Agents could mistake them for live work.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each open checkbox in PI_BUILD_PLAN.md, aqi_metric_swap_plan.md and PHASE7_PLAN.md is confirmed done, dropped, rewritten as conditional guidance without a checkbox, or moved to a task or draft
- [ ] #2 Each plan's status line matches the exploration README
<!-- AC:END -->
