---
id: PIP-63
title: 'Stoop: crowd and Excel upload path for Curated Places'
status: To Do
assignee: []
created_date: '2026-12-15T11:38:37Z'
labels:
  - stoop
  - paused
milestone: m-8
dependencies:
  - PIP-60
documentation:
  - stoop/docs/planning/current_backlog.md
  - stoop/docs/planning/workstreams.md
priority: low
type: task
project: Stoop
ordinal: 66000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Curated Places can only grow through Google Takeout and article scrapes. A submission template lets Dan and others add places by hand, and it unblocks the NYT Top 100 list, which is paywalled and too large to parse (Sprint 1 and WS7).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Gate: Dan has defined the template fields (at least name, optional address, URL, category, notes)
- [ ] #2 The pipeline is designed: template, normalize, Places resolve, stg_user_poi_manual_upload, canonical merge into dim_user_poi_v2, with new batches added to staging rather than replacing it
- [ ] #3 A template reader and normalization module exist under curated_poi/excel_upload/
- [ ] #4 The staging writer and canonical merge follow the stg_user_poi_web_scrape pattern
- [ ] #5 pipelines/ingest_curated_poi_manual_upload.py runs the path from the command line
- [ ] #6 The workflow is documented in docs/user_guide.md and docs/poi_categories.md
- [ ] #7 Gate: Dan has tested a small sample submission
- [ ] #8 One shared hardening pass covers the web-scrape and manual-upload ingestion paths
<!-- AC:END -->
