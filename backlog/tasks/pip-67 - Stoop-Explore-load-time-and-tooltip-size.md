---
id: PIP-67
title: 'Stoop: Explore load time and tooltip size'
status: To Do
assignee: []
created_date: '2026-12-15T11:38:38Z'
labels:
  - stoop
  - paused
milestone: m-9
dependencies:
  - PIP-60
documentation:
  - stoop/docs/planning/current_backlog.md
  - stoop/docs/planning/workstreams.md
priority: low
type: task
project: Stoop
ordinal: 70000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Follow-ups from the first live app review on 2026-04-28 (WS4): first paint is slow and long hover cards get cut off on small screens.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Avoidable first-paint latency in Explore is found and trimmed
- [ ] #2 Neighborhood and tract tooltips fit small screens, by being shorter or scrolling
- [ ] #3 Public POI counts roll up into higher-level buckets (such as Shopping, Culture, Food) for tooltips
<!-- AC:END -->
