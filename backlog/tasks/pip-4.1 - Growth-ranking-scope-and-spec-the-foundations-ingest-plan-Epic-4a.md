---
id: PIP-4.1
title: 'Growth ranking: scope and spec the foundations ingest (plan Epic 4a)'
status: Done
assignee:
  - '@codex'
created_date: '2026-12-15T00:13:15Z'
updated_date: '2026-12-24T22:24:37Z'
labels:
  - mdd-program
  - foundations
milestone: m-0
dependencies: []
documentation:
  - >-
    metro-deep-dive-program/issues/ny_state/rankings_and_analyses/growth/GROWTH_VISUALS_BUILD_PLAN.md
  - foundations/etl/PEP_COMPONENTS_SPEC.md
  - foundations/ROADMAP.md
parent_task_id: PIP-4
priority: high
type: docs
project: NY Series
ordinal: 5000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The scope for the PEP, IRS and ACS 1 year ingest needs a foundations spec Dan approves before any code runs.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Census PEP county alldata files are confirmed for V2020 (2010 to 2020) and the latest vintage (2020 on), including whether V2025 is published
- [x] #2 A foundations spec (foundations/etl/PEP_COMPONENTS_SPEC.md or similar) covers tables, grain (county by year by component), keys, the 2020 seam and checks
- [x] #3 The epic is added to foundations/ROADMAP.md
- [x] #4 Gate: Dan has approved the spec
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Verify official PEP county and state all-data listings and layouts for V2020 and the latest county vintage. Record exact files and interval labels.
2. Inspect foundations conventions and the Albany IRS extract. Draft the source scope, table grains and keys, 2020 seam, and layer checks for PEP, IRS county totals, annual ACS and B01003 MOEs.
3. Add a targeted foundations roadmap entry and link the draft spec from this task. Verify the doc and diff.
4. Present the spec, IRS scope and PEP vintage/window to Dan. Hold ingest until he approves and this dependency is complete.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Verified official county CSV endpoints for V2020 and V2025 via HTTP HEAD (both 200, text/csv) and compared their Census layouts. V2025 is the latest county vintage and V2026 counties are scheduled for March 2027. The draft proposes July 2012 to July 2022 with an explicit July 2020 vintage break, and national IRS totals for destination years 2012–2022 with the 2018–2022 Albany reconciliation (62 NY counties, 372 reference keys). Spec, roadmap and relative links checked. Awaiting Dan approval before any ingest. ACS 1-year scope decision follows verified PEP coverage.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Dan approved the Growth Ranking foundations spec on 2026-12-24. Verified the official V2020 and V2025 county CSVs and recorded the July 2012–July 2022 component window, July 2020 break, table grains and review checks in foundations/etl/PEP_COMPONENTS_SPEC.md. Added PIP-4 to the foundations roadmap. The IRS endpoint question is open for PIP-4.3, and the annual ACS decision follows verified PEP coverage.
<!-- SECTION:FINAL_SUMMARY:END -->
