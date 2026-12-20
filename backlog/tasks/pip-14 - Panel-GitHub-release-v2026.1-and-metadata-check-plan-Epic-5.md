---
id: PIP-14
title: 'Panel: GitHub release v2026.1 and metadata check (plan Epic 5)'
status: Done
assignee:
  - '@dan'
created_date: '2026-12-15T00:13:18Z'
updated_date: '2026-12-19T15:09:43Z'
labels:
  - panel
milestone: m-2
dependencies: []
documentation:
  - public-cbsa-panel/BUILD_PLAN.md
priority: high
type: chore
project: Public Panel
ordinal: 18000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
v2026.1 is published on Zenodo (DOI 10.5281/zenodo.23020706), but the companion GitHub release and the live citation check are still open. The Deep Dive cites the panel as its public data source, so the citation path needs to work.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 GitHub release tag v2026.1 exists as a companion code release linked to the Zenodo dataset
- [x] #2 The release notes say Zenodo is canonical, link both Zenodo DOIs, and upload no duplicate data artifacts
- [x] #3 The GitHub citation widget, license links, version DOI and concept DOI resolve to the intended release
- [x] #4 The date and outcome of the live GitHub and Zenodo metadata check are recorded in RELEASES.md
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Dan turns off the metro_micro_panel toggle in Zenodo GitHub settings; confirm the webhook is gone with gh api hooks.
2. Fix the stale "Unreleased v2026.1" heading in CHANGELOG.md (monorepo and public repo). Docs only, no data change.
3. Tag v2026.1 on that public-repo commit and publish the GitHub release: notes say Zenodo is canonical, link both DOIs, attach no data.
4. Live check: citation widget, license links, version and concept DOIs. Record date and outcome in RELEASES.md (both repos).
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-19: Dan turned off the Zenodo GitHub toggle; confirmed no webhooks remain on dberle22/metro_micro_panel. Fixed stale 'Unreleased v2026.1' CHANGELOG heading in the monorepo.

2026-12-19: Live metadata check passed (both DOIs resolve to record 23020706; Zenodo v2026.1, CC BY 4.0, Dataset, 7 files; GitHub citation box and license links work). Opened https://github.com/dberle22/metro_micro_panel/pull/1 (CHANGELOG heading + RELEASES.md record). Tag and release follow the merge.

2026-12-19: PR #1 merged (32a9e0a). Published release v2026.1 on that commit: not draft, 0 assets, page returns 200. Zenodo record still has 1 version and no GitHub-archived record was created.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Published the companion GitHub release v2026.1 on dberle22/metro_micro_panel (tag on 32a9e0a, merge of PR #1). The release notes say Zenodo is canonical, link the version DOI (10.5281/zenodo.23020706) and the concept DOI (10.5281/zenodo.23020705), and attach no data files. Before releasing, Dan turned off the Zenodo GitHub integration so the release would not create a duplicate Zenodo record titled as the dataset. Verified: no webhook on the repo, and Zenodo still holds 1 version and no GitHub-archived record. The live metadata check passed on 2026-12-19: both DOIs resolve to record 23020706; Zenodo shows v2026.1, CC BY 4.0, Dataset, 7 files; the GitHub citation box and the license and attribution links work. The result is recorded in RELEASES.md in both repos, and the stale 'Unreleased v2026.1' CHANGELOG heading is fixed.
<!-- SECTION:FINAL_SUMMARY:END -->
