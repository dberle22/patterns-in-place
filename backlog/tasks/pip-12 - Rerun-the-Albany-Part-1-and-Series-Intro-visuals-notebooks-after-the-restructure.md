---
id: PIP-12
title: >-
  Rerun the Albany Part 1 and Series Intro visuals notebooks after the
  restructure
status: To Do
assignee: []
created_date: '2026-12-15T00:13:17Z'
updated_date: '2026-12-15T00:24:33Z'
labels:
  - mdd-program
dependencies: []
references:
  - >-
    metro-deep-dive-program/issues/ny_state/metro_deep_dives/albany/part_1/ALBANY_LENS1_VISUALS.py
  - >-
    metro-deep-dive-program/issues/ny_state/primer/series_intro/WHAT_NY_IS_VISUALS.py
documentation:
  - metro-deep-dive-program/issues/ny_state/upstate_downstate_repo_context.md
priority: low
type: chore
project: NY Series
ordinal: 16000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Both notebooks had their paths checked after the folder restructure but weren't run, because running them rewrites draft PNGs. Three Albany maps (e6, e6b, e9) change by a few pixels on every run, so a changed PNG doesn't always mean a changed exhibit.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Both notebooks run headless from the repo root without errors
- [ ] #2 PNG changes are reviewed and any real change is explained
- [ ] #3 The open issues row in the repo context is removed
<!-- AC:END -->
