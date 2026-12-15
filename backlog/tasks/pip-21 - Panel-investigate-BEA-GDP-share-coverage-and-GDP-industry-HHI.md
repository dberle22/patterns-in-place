---
id: PIP-21
title: 'Panel: investigate BEA GDP-share coverage and GDP industry HHI'
status: To Do
assignee: []
created_date: '2026-12-15T00:13:20Z'
updated_date: '2026-12-15T00:24:33Z'
labels:
  - panel
milestone: m-3
dependencies: []
references:
  - public-cbsa-panel/FUTURE_RELEASE_NOTES.md
documentation:
  - public-cbsa-panel/BUILD_PLAN.md
priority: low
type: spike
project: Public Panel
ordinal: 25000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
BEA GDP-share fields are sparse in v2026.1 (HHI covers 147 of 935 CBSAs in 2024), which keeps them out of headlines. It's unclear whether this is source suppression or aggregation behavior, and that decides whether v2 retains, recalculates or defers them.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Professional GDP share is profiled end to end: raw county CAGDP9 lines 60, 64 and 65 by year, suppression and null handling through county-to-CBSA aggregation, and whether all-component completeness creates avoidable nulls
- [ ] #2 Education and health GDP share (CAGDP9 line 68) is investigated with the same method, naming the source or aggregation mechanism for each missingness pattern
- [ ] #3 After both reviews, the 147 of 935 HHI result is reproduced, its cause determined, and retain, recalculate or defer is recommended
- [ ] #4 Each investigation's evidence, decision and any proposed contract change is written in FUTURE_RELEASE_NOTES.md, with no change to a published v2026.1 artifact
<!-- AC:END -->
