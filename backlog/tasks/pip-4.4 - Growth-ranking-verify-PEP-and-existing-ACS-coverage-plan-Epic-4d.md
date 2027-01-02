---
id: PIP-4.4
title: 'Growth ranking: verify PEP and existing ACS coverage (plan Epic 4d)'
status: Done
assignee:
  - '@codex'
created_date: '2026-12-15T00:13:15Z'
updated_date: '2026-12-27T15:58:09Z'
labels:
  - mdd-program
  - foundations
milestone: m-0
dependencies:
  - PIP-4.2
documentation:
  - >-
    metro-deep-dive-program/issues/ny_state/rankings_and_analyses/growth/GROWTH_VISUALS_BUILD_PLAN.md
  - foundations/etl/PEP_COMPONENTS_SPEC.md
parent_task_id: PIP-4
priority: medium
type: feature
project: NY Series
ordinal: 8000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Per the 2026-12-27 scope decision, use PEP for annual population and components. Use the existing ACS 5-year population and nativity estimates for the ranking and endpoint decomposition. Defer annual ACS nativity and the B01003 MOE pull. The about-flat flag is descriptive.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Verify annual PEP population and components coverage for views 1f and 4c across all 27 NY CBSAs, with the 2020 seam documented.
- [x] #2 Verify existing ACS 5-year population and nativity at the 2014 and 2024 endpoints against full 2023 CBSA county sums, and record 2025 ACS 1-year nativity coverage for comparison.
- [x] #3 Dan has confirmed the ACS scope decision and the existing about-flat rule is recorded in the build plan and PIP-5.
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Verify PEP coverage across both vintages and full 2023 CBSA membership.
2. Compare existing 5-year endpoint population and nativity with independent county sums, and inspect the 2025 annual nativity publication footprint.
3. Record Dan’s decision and align PIP-5 methods criteria with the descriptive about-flat rule.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
PEP covers all 27 NY CBSAs for every measure across both vintages. Published 2025 annual ACS nativity covers 20 of 27 NY CBSAs and 38 of 62 NY counties. Existing warehouse ACS 5-year 2014 and 2024 population, native-born and foreign-born counts match independent 2023 county totals exactly at both endpoints for every NY CBSA. The unrounded absolute change below 1% rule identifies Syracuse, Amsterdam, Rochester and Kingston.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Reviewed available PEP and ACS coverage with Dan. The current piece uses PEP annual population and components and existing ACS 5-year endpoint population and nativity. Deferred annual ACS nativity and the B01003 MOE pull. The plan and PIP-5 use the descriptive about-flat rule for changes under 1%.
<!-- SECTION:FINAL_SUMMARY:END -->
