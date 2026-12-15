---
id: PIP-39
title: Reconcile engine build plans with delivered work
status: Review
assignee:
  - '@claude'
created_date: '2026-12-15T00:28:27Z'
updated_date: '2026-12-15T01:51:36Z'
labels:
  - mdd-program
dependencies: []
documentation:
  - metro-deep-dive-program/engines/geography/GEOGRAPHY_ENGINE_BUILD_PLAN.md
  - >-
    metro-deep-dive-program/engines/infrastructure/INFRASTRUCTURE_ENGINE_BUILD_PLAN.md
  - metro-deep-dive-program/engines/poi/POI_ENGINE_BUILD_PLAN.md
  - metro-deep-dive-program/docs/build_sequence.md
priority: low
type: docs
project: Deep Dive Program
ordinal: 43000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Engine plans have open checkboxes for work that consumers already delivered. Geography section 10 (Place-to-CBSA membership) shows open, but Q3's plan records it as built. Others are conditional guidance (only when a consumer needs it), not work. Agents reading them could redo finished work. This also covers the known lag in build_sequence.md's Where we are section.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Each open checkbox in the Geography (sections 5, 8, 10), Infrastructure (section 6) and POI (section 6) plans is confirmed done, dropped, rewritten as conditional guidance without a checkbox, or moved to a Backlog.md task
- [x] #2 build_sequence.md's Where we are section matches the per-analysis READMEs, and the open status question in docs/STATUS.md is removed
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. For each open checkbox in Geography sections 5, 8 and 10, Infrastructure section 6 and POI section 6, find evidence in the consumer plans (Q3 plan and audit, Q4 plan, Q6 and Regional Role specs, Internal Structure closeout, build_sequence).
2. Tick items with evidence, adding a dated note naming the evidence; rewrite only-when items as conditional guidance without a checkbox; point promotion and unchanged-interface items to pip-40.
3. Rewrite build_sequence.md Where we are to match the per-analysis READMEs and STATUS.md, pointing to Backlog.md for next steps.
4. Remove the open status question from docs/STATUS.md.
5. Verify no open checkboxes remain in the three engine sections and commit.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Evidence (2026-12-14): Geography s10 is recorded done in the Q3 plan (Geography dependency section). Internal Structure closeout lists mart_geography allocation and current display geometry as consumed. Q6 reports silver.xwalk_cbsa_county and uses tract-to-Place allocation edges; Regional Role reads mart_geography region lenses. Q3 audit reuses the Geography 2010-2020 temporal crosswalk. Infrastructure: Richmond and Jacksonville candidates validated with a versioned handoff (build_sequence, plan s5). POI: Q4 workbench uses 52,550 Richmond and 74,279 Jacksonville POIs. No record yet of which POI interfaces were used unchanged: moved to pip-40.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Reconciled the Geography, Infrastructure and POI engine plans against what consumers delivered. Ticked 13 items with evidence from the consumer plans (Geography s10 Place-to-CBSA membership, s8 consumer integration; Infrastructure Richmond and Jacksonville run; POI supply to Q4), rewrote 7 only-when items as conditional guidance without checkboxes, and pointed promotion and unchanged-interface recording to pip-40. Rewrote build_sequence.md Where we are as a current table linked to Backlog.md tasks, and removed the matching open question from docs/STATUS.md. Verified: zero open checkboxes remain in the three engine plans. Risk: ZCTA allocation has no consumer yet, noted in the Geography plan rather than tracked.
<!-- SECTION:FINAL_SUMMARY:END -->
