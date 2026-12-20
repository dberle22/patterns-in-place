---
id: PIP-20
title: 'Panel: release workflow and version guards'
status: To Do
assignee: []
created_date: '2026-12-15T00:13:19Z'
updated_date: '2026-12-20T12:52:15Z'
labels:
  - panel
milestone: m-2
dependencies: []
documentation:
  - public-cbsa-panel/BUILD_PLAN.md
priority: high
type: feature
project: Public Panel
ordinal: 24000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Every immutable version needs automated guards and a documented human approval before upload, so a v2 can't ship with a mismatched version or an unreviewed coverage change.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A release workflow checks tag, path and manifest version agreement before an upload
- [ ] #2 Release-to-release schema and coverage comparisons run against the prior manifest
- [ ] #3 The human review and approval step for every immutable version is documented
<!-- AC:END -->
