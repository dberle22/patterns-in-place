---
id: PIP-5
title: 'Growth ranking: components of change, QS4 (plan Epic 5)'
status: Done
assignee:
  - '@codex'
created_date: '2026-12-15T00:13:16Z'
updated_date: '2026-12-28T11:46:01Z'
labels:
  - mdd-program
milestone: m-0
dependencies:
  - PIP-4
documentation:
  - >-
    metro-deep-dive-program/issues/ny_state/rankings_and_analyses/growth/GROWTH_VISUALS_BUILD_PLAN.md
priority: high
type: feature
project: NY Series
ordinal: 9000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
What is driving the change: immigration holding up the totals in the middle of the list (plan finding 9). Uses the PEP components and IRS totals from Epic 4. PEP and ACS totals won't match (R34): the text uses ACS for the ranking and PEP for shares of change, and says so.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 sql/growth_components.sql, sql/growth_annual.sql and sql/growth_nativity.sql exist
- [x] #2 Views 4a to 4e and 1f are built
- [x] #3 5e compares PEP and ACS change by CBSA. 5b applies the descriptive about-flat flag to absolute ACS 5-year change under 1%, using unrounded estimates.
- [x] #4 Dated QS4 reads are written
- [x] #5 Gate: Dan has reviewed the reads
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Query governed ACS nativity, PEP annual stocks and components, and IRS county totals on the existing geography definitions. Verify endpoint coverage, components accounting, the July 2020 base change, and IRS disclosure coverage.
2. Add views 1f and 4a–4e, then compare PEP and ACS by CBSA in 5e and show the existing unrounded ACS about-flat rule in 5b.
3. Run the full notebook in the locked NY Series environment, render the exploration charts, record dated QS4 reads, and bring the result to Dan’s review gate.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-28: Built QS4 views 4a–4e, 1f and methods views 5b and 5e. Verified complete PEP coverage for 27 CBSAs and four state benchmarks, all 465 annual component balances, and exact stock reconciliation across the separate July 2020 revision. ACS nativity matched all QS1 populations. The IRS published domestic totals cover all 27 CBSAs in 2018–2022. The locked environment passed marimo check --strict and the complete headless notebook, including QS1–QS3. Rendered and inspected all five charts. Added dated reads to the notebook and plan. Dan’s review remains open.

Dan approved the QS4 exploration on 2026-12-28 and highlighted the PEP components chart. The dated review in the build plan records the July 2020 revision split and a comparison of the 50 state rows on the same PEP window.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Built and verified the QS4 components, nativity, annual population and IRS views, plus the ACS–PEP comparison and ACS about-flat flag. All 465 full-year component balances reconciled, and the decade components plus the July 2020 revision match the endpoint stock changes. Dan approved the exploration on 2026-12-28 and highlighted the PEP components chart. New York ranked fourth in net international migration and had the largest net domestic loss among the 50 states. Exhibit selection is tracked in PIP-6.
<!-- SECTION:FINAL_SUMMARY:END -->
