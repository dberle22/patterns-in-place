---
id: PIP-80
title: 'Stoop: StreetEasy and Zillow listing parsers'
status: To Do
assignee: []
created_date: '2026-12-15T11:38:42Z'
labels:
  - stoop
  - paused
milestone: m-13
dependencies:
  - PIP-60
documentation:
  - stoop/docs/planning/current_backlog.md
priority: low
type: task
project: Stoop
ordinal: 83000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Property Listings is a 22-row placeholder. Search Phase 2 needs real listings, captured from saved HTML pages (Sprint 6).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Gate: Dan has saved 10 to 20 StreetEasy and 10 to 20 Zillow listing pages under data/raw/scraped/raw/
- [ ] #2 Both parsers extract price, beds, baths, address, unit, no_fee, available_date and source URL into contracts/listing_csv_contract.md
- [ ] #3 pipelines/ingest_property_streeteasy.py and ingest_property_zillow.py run the parsers
- [ ] #4 Gate: Dan has reviewed the first normalized CSV from each source
- [ ] #5 The full path runs: normalize, geocode, load dim_property_listing, build fct_property_context
<!-- AC:END -->
