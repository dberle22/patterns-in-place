---
id: PIP-26
title: 'Position Trajectory: headless QA and interactive review'
status: To Do
assignee: []
created_date: '2026-12-15T00:28:24Z'
labels:
  - mdd-program
milestone: m-4
dependencies: []
documentation:
  - >-
    metro-deep-dive-program/analyses/position/trajectory/POSITION_TRAJECTORY_SPEC.md
priority: medium
type: task
project: Intelligence
ordinal: 30000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Trajectory's query surfaces and notebook are implemented, but headless QA and interactive review are pending. The Time-Series pilot is meant to be reviewed through this surface, where metric evidence can be inspected in context (build sequence).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Query-level uniqueness, coverage, endpoint and nested-threshold checks run
- [ ] #2 trajectory.py exists separately from the notebook
- [ ] #3 CBSA-specific HTML QA outputs are written without writing derived data
- [ ] #4 Richmond notebook values reconcile to the four mart tables
- [ ] #5 One standout-signal metro and one ordinary-signal metro are tested
- [ ] #6 One confirmed or emerging turn and one no_turn_signal case are tested
- [ ] #7 Invalid frame and window combinations cannot be selected
- [ ] #8 Dan has reviewed the rendered notebook in the VS Code Marimo view and in marimo edit
- [ ] #9 The spec status is updated
<!-- AC:END -->
