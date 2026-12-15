---
id: PIP-6
title: 'Growth ranking: exhibit selection and print build (plan Epic 6)'
status: To Do
assignee: []
created_date: '2026-12-15T00:13:16Z'
updated_date: '2026-12-15T00:24:34Z'
labels:
  - mdd-program
milestone: m-0
dependencies:
  - PIP-1
  - PIP-2
  - PIP-3
  - PIP-5
documentation:
  - >-
    metro-deep-dive-program/issues/ny_state/rankings_and_analyses/growth/GROWTH_VISUALS_BUILD_PLAN.md
  - metro-deep-dive-program/issues/VISUALS_BUILD_RULES.md
priority: high
type: feature
project: NY Series
ordinal: 10000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Turns the explored views into print exhibits for the piece (provisionally e1 to e4 in the plan), sized for a lighter piece (E16).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Phase 2 gate: Dan has picked the view for each claim and the plan's exhibit table is filled
- [ ] #2 Open decision 8 (whether to roll to the ACS 2021 to 2025 release) is settled
- [ ] #3 GROWTH_VISUALS.py exists and queries are promoted (moved, not copied)
- [ ] #4 Each exhibit is built one at a time: data cell with asserts, settings cell, draw cell, marimo check, headless run, PNG reviewed
- [ ] #5 Gate: Dan has reviewed each draft
<!-- AC:END -->
