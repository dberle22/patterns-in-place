---
id: PIP-15
title: 'Panel: Source Cooperative mirror, if access is granted'
status: To Do
assignee:
  - '@dan'
created_date: '2026-12-15T00:13:18Z'
updated_date: '2026-12-24T11:57:32Z'
labels:
  - panel
milestone: m-2
dependencies: []
documentation:
  - public-cbsa-panel/BUILD_PLAN.md
priority: low
type: chore
project: Public Panel
ordinal: 19000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Source Cooperative may become an optional query-oriented mirror if beta-publisher access is approved. It must not block a future release.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Beta-publisher access is requested
- [ ] #2 If granted, a mirror exists using the identical Zenodo filenames and checksums; if not, the outcome is recorded and this task is closed
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-19: Source Cooperative approved the beta-publisher request by email on 2026-10-15 (Michelle Roby, Radiant Earth). Next step: Dan replies with his Source username (account already exists per BUILD_PLAN Epic 5) and says whether he wants an organization account; they then grant repository creation. The reply had not been sent as of 2026-12-19.

2026-12-19: Dan replied to Source Cooperative with his username, using his personal account (no organization account: Patterns in Place is not a formal organization). The reply said Zenodo is the canonical archive and Source would host a mirror with the same files. Waiting on repository-creation permission.

2026-12-24: Dan decided the launch (pip-18) no longer waits for this task; launch copy points to Zenodo only. If the mirror is built, it is announced in its own post or with a later release.
<!-- SECTION:NOTES:END -->
