---
id: PIP-39
title: Reconcile engine build plans with delivered work
status: To Do
assignee: []
created_date: '2026-12-15T00:28:27Z'
labels:
  - mdd-program
dependencies: []
documentation:
  - metro-deep-dive-program/engines/geography/GEOGRAPHY_ENGINE_BUILD_PLAN.md
  - >-
    metro-deep-dive-program/engines/infrastructure/INFRASTRUCTURE_ENGINE_BUILD_PLAN.md
  - metro-deep-dive-program/engines/poi/POI_ENGINE_BUILD_PLAN.md
  - metro-deep-dive-program/docs/build_sequence.md
priority: low
type: docs
project: Deep Dive Program
ordinal: 43000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Engine plans have open checkboxes for work that consumers already delivered. Geography section 10 (Place-to-CBSA membership) shows open, but Q3's plan records it as built. Others are conditional guidance (only when a consumer needs it), not work. Agents reading them could redo finished work. This also covers the known lag in build_sequence.md's Where we are section.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each open checkbox in the Geography (sections 5, 8, 10), Infrastructure (section 6) and POI (section 6) plans is confirmed done, dropped, rewritten as conditional guidance without a checkbox, or moved to a Backlog.md task
- [ ] #2 build_sequence.md's Where we are section matches the per-analysis READMEs, and the open status question in docs/STATUS.md is removed
<!-- AC:END -->
