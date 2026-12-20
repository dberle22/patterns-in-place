---
id: PIP-83
title: 'Panel: build and publish v3 (ACS 2021–2025 refresh)'
status: To Do
assignee:
  - '@dan'
created_date: '2026-12-20T12:52:15Z'
updated_date: '2026-12-20T13:09:18Z'
labels:
  - panel
milestone: m-3
dependencies:
  - PIP-23
  - PIP-19
  - PIP-84
priority: medium
type: feature
ordinal: 88000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Census targets January 2027 for the 2021–2025 ACS 5-year estimates (statement of 2026-12-04; no exact day yet). v3 adds that panel year, plus newer HUD FMR and BEA county GDP years if they are available. If v2 slips close to the ACS release, fold v2 and v3 into one version rather than ship two a few weeks apart. BEA GDP-share changes come in only if pip-21 has finished.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Panel year 2025 is added from ACS 2021–2025, and newer HUD and BEA years are added where published
- [ ] #2 The candidate passes the release workflow from pip-20, including the comparison with v2
- [ ] #3 Dan has approved the changelog and coverage diff
- [ ] #4 v3 is published as a new Zenodo version under the existing concept DOI, with no earlier version modified
<!-- AC:END -->
