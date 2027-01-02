---
id: PIP-4.2
title: 'Growth ranking: PEP components of change into foundations (plan Epic 4b)'
status: Done
assignee:
  - '@codex'
created_date: '2026-12-15T00:13:15Z'
updated_date: '2026-12-27T15:57:24Z'
labels:
  - mdd-program
  - foundations
milestone: m-0
dependencies:
  - PIP-4.1
documentation:
  - >-
    metro-deep-dive-program/issues/ny_state/rankings_and_analyses/growth/GROWTH_VISUALS_BUILD_PLAN.md
  - foundations/etl/PEP_COMPONENTS_SPEC.md
  - foundations/data_dictionary/layers/staging/staging__pep_components.md
  - foundations/data_dictionary/layers/gold/gold__pep_cbsa_components.md
parent_task_id: PIP-4
priority: high
type: feature
project: NY Series
ordinal: 6000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Census PEP components (births, deaths, domestic and international migration) are the real answer to what holds up New York's population totals (QS4, view 4b).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 foundations/etl/staging/get_pep_components.R downloads and keeps population, births, deaths, natural increase, international, domestic, net migration and residual by county and year
- [x] #2 Staging is inspected: county count per year, Connecticut planning regions after 2020, NY State totals against the Census state file
- [x] #3 Data review gate (R14): Dan has reviewed the staging check output
- [x] #4 Silver table (long, keyed by county GEOID and year) and a Gold or mart rollup to 2023 CBSAs exist
- [x] #5 Checks pass: components sum to population change within the residual, and the CBSA rollup matches county sums
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Land V2020 and V2025 county and embedded state rows at source vintage/year grain, with the two state files for QA. Verify actual fields, county coverage, Connecticut and NY reconciliation.
2. Bring the staging checks to Dan for R14 review before writing Silver.
3. After staging approval, standardize long Silver and verify population/component identities and the July 2020 seam.
4. Build the 2023 CBSA rollup after Silver verification, verify complete membership sums and identify coverage gaps. Update pipeline wiring and data dictionary once layers work, then bring PEP coverage evidence for the ACS decision.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Staging landed in the canonical warehouse. Clean-room run downloaded both official county CSVs and matched the warehouse table exactly (zero rows in either direction). Verified 54,304 rows, 20 columns, unique keys, correct dates/FIPS and no missing measure values. V2020 has 3,143 counties per year and 8 legacy CT counties; V2025 has 3,144 and 9 CT planning regions. In all 17 vintage-year observations the 62-county NY sum and embedded state row match the separate same-vintage state file for all nine measures, and both April bases match. July 2020 NY population is 19,336,776 in V2020 and 20,122,262 in V2025. Awaiting R14 review before Silver.

Dan approved the staging checks on 2026-12-27.

Verified 480,933 unique Silver rows and all within-vintage component identities. The July 2012–July 2022 seam identity passes for all 3,135 comparable counties. The 143,055 Gold rows match independent 2023 member-county sums and coverage counts. All 27 NY CBSAs are complete for all measures in both vintages; seven Connecticut and ten Puerto Rico CBSAs have historical coverage gaps, documented in the Gold contract.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Landed Census PEP V2020/V2025 in county Silver and on 2023 CBSA boundaries in Gold. All 480,933 Silver keys and 143,055 Gold keys are unique. County accounting, July 2020 vintage separation, independent CBSA sums and New York coverage passed. All 27 NY CBSAs have complete annual stock and component coverage. Dan cleared staging on 2026-12-27.
<!-- SECTION:FINAL_SUMMARY:END -->
