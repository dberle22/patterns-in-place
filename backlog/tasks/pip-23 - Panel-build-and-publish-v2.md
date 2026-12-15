---
id: PIP-23
title: 'Panel: build and publish v2'
status: To Do
assignee: []
created_date: '2026-12-15T00:13:20Z'
updated_date: '2026-12-15T00:24:33Z'
labels:
  - panel
milestone: m-3
dependencies:
  - PIP-20
  - PIP-21
  - PIP-22
documentation:
  - public-cbsa-panel/BUILD_PLAN.md
priority: low
type: feature
project: Public Panel
ordinal: 27000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Any v2 correction or refresh must leave the published v2026.1 record untouched and go through the same verification as the first release.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A new candidate directory is built and the manifest and coverage report are regenerated
- [ ] #2 The public artifact verifier passes and the candidate is compared with v2026.1
- [ ] #3 Dan has approved the changelog and coverage diff
- [ ] #4 v2 is published as a new Zenodo version under the existing concept DOI, with no files in v2026.1 modified or replaced
<!-- AC:END -->
