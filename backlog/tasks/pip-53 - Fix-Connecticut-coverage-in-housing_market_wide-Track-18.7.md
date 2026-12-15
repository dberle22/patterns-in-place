---
id: PIP-53
title: Fix Connecticut coverage in housing_market_wide (Track 18.7)
status: To Do
assignee: []
created_date: '2026-12-15T01:49:13Z'
labels:
  - foundations
dependencies: []
documentation:
  - foundations/ROADMAP.md
priority: low
type: bug
project: Foundations
ordinal: 57000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
All Connecticut CBSAs are missing from gold.housing_market_wide because CT restructured its county-equivalent geography and Zillow and FHFA publish under the legacy CBSA codes. Any analysis using Zillow or FHFA for CT metros hits this. Puerto Rico is a source coverage boundary, not a bug.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A join audit between gold.dim_geo and gold.housing_market_wide lists every CBSA with zero Zillow or FHFA rows
- [ ] #2 The 2020-vintage CBSA code remapping used elsewhere (Track 9 SLD, the QCEW staging fix) is applied to the CT rows
- [ ] #3 CT CBSA rows populate in silver.zillow_zhvi, silver.zillow_zori and silver.fhfa_hpi before Gold is rebuilt
- [ ] #4 Puerto Rico is documented as excluded
<!-- AC:END -->
