---
id: PIP-64
title: 'Stoop: finish the Bon Appetit and NY Mag curated sources'
status: To Do
assignee: []
created_date: '2026-12-15T11:38:38Z'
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
ordinal: 67000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Two of the four semi-manual sources are loaded (Wanderlog, Michelin). Bon Appetit is exported as a clean 100-row CSV but not resolved; NY Mag has run, but its source review was never signed off (WS6 Phase 4).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Gate: Dan has reviewed the Bon Appetit CSV and decided whether article-level source URLs are acceptable
- [ ] #2 Bon Appetit has run through ingest_curated_poi_web_scrape, its QA outputs are reviewed, and it is marked loaded in config
- [ ] #3 Gate: Dan has confirmed the NY Mag semi-manual source or moved it to manual_seed
<!-- AC:END -->
