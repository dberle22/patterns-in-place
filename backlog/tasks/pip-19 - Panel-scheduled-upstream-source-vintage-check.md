---
id: PIP-19
title: 'Panel: scheduled upstream source vintage check'
status: To Do
assignee: []
created_date: '2026-12-15T00:13:19Z'
updated_date: '2026-12-15T00:24:33Z'
labels:
  - panel
milestone: m-3
dependencies: []
documentation:
  - public-cbsa-panel/BUILD_PLAN.md
priority: low
type: feature
project: Public Panel
ordinal: 23000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A refresh should start when a source publishes a newer vintage, not when someone happens to notice.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A scheduled check detects newer ACS, BEA, HUD FMR and delineation vintages
- [ ] #2 It opens an issue when a newer source is detected
<!-- AC:END -->
