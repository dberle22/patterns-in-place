---
id: PIP-3
title: 'Growth ranking: geography, QS2 (plan Epic 3)'
status: Done
assignee:
  - '@codex'
created_date: '2026-12-15T00:13:14Z'
updated_date: '2026-12-28T11:23:42Z'
labels:
  - mdd-program
milestone: m-0
dependencies:
  - PIP-2
documentation:
  - >-
    metro-deep-dive-program/issues/ny_state/rankings_and_analyses/growth/GROWTH_VISUALS_BUILD_PLAN.md
priority: high
type: feature
project: NY Series
ordinal: 3000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Where in the state growth is happening: Hudson Valley and the Capital District against the Southern Tier and North Country. One statewide map at most, since the Series Intro already has three. Tract maps are out because of the 2010 tract vintage gate.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 sql/growth_county.sql exists and returns all 62 NY counties for both years
- [x] #2 Views 2a to 2c are built as quick maps in house colors, without print polish
- [x] #3 Dated QS2 reads are written
- [x] #4 Gate: Dan has reviewed the map and reads
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Query the QS1 county seed, ACS endpoints, and 2023 membership. Verify 62 unique counties and exact reconciliation to regional benchmarks.
2. Add both QS2 maps and the regional table. Reuse the Series Intro geometry, check map coverage, and show the five NYC counties within Downstate.
3. Run marimo check and the complete notebook headless, inspect both rendered maps, and record dated reads. Bring the views to Dan and leave the review criterion open.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-28: Built QS2 views 2a–2c using the QS1 ACS endpoints, the downstate_core seed and 2023 membership. Verified 62 unique counties, 124 endpoint populations, drawable joins for 62 county and 27 CBSA shapes, and exact agreement with all eight regional benchmark totals. The locked NY Series environment passed marimo check --strict and the full headless notebook, including QS1 and QS3. Rendered and inspected both map previews and recorded four dated reads in the notebook and build plan. Awaiting Dan’s review. PIP-6 owns exhibit selection.

Dan approved the maps and reads on 2026-12-28. A county-by-county comparison confirmed that the Downstate seed exactly matches the 10 New York counties of the New York CBSA.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Built and verified the county and CBSA population growth maps and the Downstate, NYC and Rest of State table. Both maps have complete geometry coverage, and county totals match all eight regional benchmark values. The New York metro’s 10 New York counties accounted for 99.7% of statewide net growth. The Rest of State added 853 people, with gains visible in the Mid-Hudson Valley and Albany area. Dan approved QS2 on 2026-12-28. Exhibit selection is tracked in PIP-6.
<!-- SECTION:FINAL_SUMMARY:END -->
