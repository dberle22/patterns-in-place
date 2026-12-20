---
id: PIP-23
title: 'Panel: build and publish v2 (full industry breakdown)'
status: To Do
assignee: []
created_date: '2026-12-15T00:13:20Z'
updated_date: '2026-12-20T12:52:15Z'
labels:
  - panel
milestone: m-2
dependencies:
  - PIP-20
  - PIP-23.2
  - PIP-23.1
  - PIP-82
documentation:
  - public-cbsa-panel/BUILD_PLAN.md
priority: high
type: feature
project: Public Panel
ordinal: 27000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
v2 publishes all 13 ACS industry sector shares and fixes the Española, NM 2018 NaN defect, so the launch can run on the full industry breakdown. It ships soon, ahead of the ACS 2021–2025 refresh, which becomes v3. Decided 2026-12-20. Any v2 correction or refresh must leave the published v2026.1 record untouched and go through the same verification as the first release.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A new candidate directory is built and the manifest and coverage report are regenerated
- [ ] #2 The public artifact verifier passes and the candidate is compared with v2026.1
- [ ] #3 Dan has approved the changelog and coverage diff
- [ ] #4 v2 is published as a new Zenodo version under the existing concept DOI, with no files in v2026.1 modified or replaced
<!-- AC:END -->
