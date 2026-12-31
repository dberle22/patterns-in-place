---
id: PIP-17
title: 'Panel: launch materials (plan Epic 6)'
status: Done
assignee:
  - '@claude'
created_date: '2026-12-15T00:13:19Z'
updated_date: '2026-12-24T21:45:59Z'
labels:
  - panel
milestone: m-2
dependencies:
  - PIP-16
documentation:
  - public-cbsa-panel/BUILD_PLAN.md
  - public-cbsa-panel/public_cbsa_panel_spec.md
priority: medium
type: docs
project: Public Panel
ordinal: 21000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Outreach channels each need ready-to-post material. Don't promise a remote DuckDB endpoint until one is actually operated.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A 100 word dataset description reusable across Data Is Plural, NICAR and the repo is drafted
- [x] #2 The downloadable DuckDB quickstart query is a tested copy and paste block
- [x] #3 A screenshot or code snippet shows the query returning rows, for social
- [x] #4 Channel-specific copy is drafted for Data Is Plural, NICAR-L, X, Cloud-Native Geospatial Forum and LinkedIn
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Drafts in public-cbsa-panel/launch/: LAUNCH_MATERIALS.md (100-word description, quickstart, rows snippet, channel copy) and POSTING_CHECKLIST.md for pip-18.
2. Quickstart downloads one Parquet file from the Zenodo v2026.2 record and queries it with the DuckDB CLI; tested in an empty folder on DuckDB 1.0.0, 1.4.1 and 2.0.1.
3. Every claim checked against v2026.2 and the pip-16 analysis; no remote endpoint offered.
4. Dan reviews drafts before closing.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-22: Drafts written in public-cbsa-panel/launch/. Quickstart (launch/quickstart.sql) tested in an empty folder holding only economics_industry_wide.parquet fetched from the public Zenodo URL (md5 match): same 10 rows on DuckDB CLI 2.0.1 and Python duckdb 1.0.0 and 1.4.1. The doc copy and the NICAR copy are identical to the tested file. Description is 100 words. Copy states 935 CBSAs from 2022, 928 before. CNG: only an intro post is drafted; the architecture write-up the spec calls for is not written. Flagged, not changed: the public repo examples/quickstart.sql and quickstart.py read from a Source Cooperative URL that is not live, and quickstart.py needs pandas, which the panel env lacks. Waiting on Dan review.

2026-12-24: Dan's decisions: launch on Zenodo only (no Source Cooperative wait); social thread goes to X first, Bluesky later; document the Python quickstart's dependencies (pandas is fine for users). AC 4 changed from Bluesky to X. In scope now: repoint examples/ quickstarts from the Source Cooperative URL to downloaded files and document their dependencies.

2026-12-24: Examples tested on the v2026.2 download: SQL (DuckDB CLI 2.0.1), Python (duckdb + pandas) and R (DBI + duckdb 2.0.1) return the same top 10. Public repo PR opened: dberle22/metro_micro_panel#3 (examples read a downloaded release, README lists dependencies). Waiting on Dan's review of the PR and the launch copy.

2026-12-24: Dan merged dberle22/metro_micro_panel#3 (ff1ad46) and approved the launch copy, with one wording edit to the dataset description.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Drafted the v2026.2 launch materials in public-cbsa-panel/launch/: a 100-word dataset description, a copy-and-paste DuckDB quickstart that downloads one Parquet file from Zenodo record 25484415 and returns the 10 least diverse areas (tested in an empty folder on DuckDB 1.0.0, 1.4.1 and 2.0.1), the rows-returned snippet, and copy for Data Is Plural, NICAR-L, an X thread (Bluesky later), a Cloud-Native Geospatial Forum intro and LinkedIn (held for a usage story), plus POSTING_CHECKLIST.md for pip-18. Every claim reproduces from v2026.2; no remote endpoint is offered. Per Dan's decisions the launch points to Zenodo only and the thread goes to X first; the spec, build plan and pip-15/pip-18 were updated. The example quickstarts (SQL, Python with pandas, R) now read downloaded files and list their dependencies, merged to the public repo in PR #3. Open: the CNG architecture write-up itself is not drafted (pip-18 AC 4).
<!-- SECTION:FINAL_SUMMARY:END -->
