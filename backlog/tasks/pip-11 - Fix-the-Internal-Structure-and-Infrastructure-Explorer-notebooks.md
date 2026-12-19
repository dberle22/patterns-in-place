---
id: PIP-11
title: Fix the Internal Structure and Infrastructure Explorer notebooks
status: To Do
assignee: []
created_date: '2026-12-15T00:13:17Z'
updated_date: '2026-12-15T00:24:32Z'
labels:
  - mdd-program
dependencies: []
references:
  - >-
    metro-deep-dive-program/analyses/position/internal_structure/POSITION_INTERNAL_STRUCTURE_NOTEBOOK.py
  - >-
    metro-deep-dive-program/analyses/position/internal_structure/POSITION_INTERNAL_STRUCTURE_PART2_NOTEBOOK.py
  - >-
    metro-deep-dive-program/engines/infrastructure/INFRASTRUCTURE_EXPLORATION_NOTEBOOK.py
documentation:
  - metro-deep-dive-program/issues/ny_state/NY_STATEWIDE_DATA_BUILD_PLAN.md
priority: low
type: bug
project: NY Series
ordinal: 15000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Three notebooks crash as committed, for every market (found by headless testing 2026-11-02; bugs predate the NY work). The statewide data plan's Notebook fixes section lists each bug with line numbers and the fix. Pick up when a NY piece first needs one; until then, query the marts and Parquet outputs directly.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Internal Structure Part 1 runs without workarounds for its default market and a NY market
- [ ] #2 Internal Structure Part 2 runs for Rochester, Corning, NYC and Richmond, with each map viewed, and the statewide run question (clip or CBSA-level runs) is decided
- [ ] #3 Infrastructure Explorer starts and runs for New York State and Richmond, and changing the selected run changes the results
- [ ] #4 The open issues row in the repo context is removed
<!-- AC:END -->
