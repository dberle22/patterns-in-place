---
id: PIP-14
title: 'Panel Epic 5: GitHub release v2026.1 and metadata check'
status: To Do
assignee:
  - '@dan'
created_date: '2026-12-15T00:13:18Z'
labels:
  - panel
milestone: m-2
dependencies: []
documentation:
  - public-cbsa-panel/BUILD_PLAN.md
priority: medium
type: chore
ordinal: 18000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
v2026.1 is published on Zenodo (DOI 10.5281/zenodo.23020706), but the companion GitHub release and the live citation check are still open. The Deep Dive cites the panel as its public data source, so the citation path needs to work.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 GitHub release tag v2026.1 exists as a companion code release linked to the Zenodo dataset
- [ ] #2 The release notes say Zenodo is canonical, link both Zenodo DOIs, and upload no duplicate data artifacts
- [ ] #3 The GitHub citation widget, license links, version DOI and concept DOI resolve to the intended release
- [ ] #4 The date and outcome of the live GitHub and Zenodo metadata check are recorded in RELEASES.md
<!-- AC:END -->
