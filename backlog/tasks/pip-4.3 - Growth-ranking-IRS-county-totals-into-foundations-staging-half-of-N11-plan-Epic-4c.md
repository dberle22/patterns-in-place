---
id: PIP-4.3
title: >-
  Growth ranking: IRS county totals into foundations, staging half of N11 (plan
  Epic 4c)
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
  - metro-deep-dive-program/issues/NATIONAL_FOLLOWUPS.md
  - foundations/etl/PEP_COMPONENTS_SPEC.md
  - foundations/data_dictionary/layers/silver/silver__irs_county_totals.md
parent_task_id: PIP-4
priority: high
type: feature
project: NY Series
ordinal: 7000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
IRS county pair sums undercount moves (N11), so net migration can have the wrong sign. Albany worked around it with a CSV extract outside the warehouse. Staging the IRS Total Migration rows is the first half of the N11 fix and gives QS4 a second source for domestic migration.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 get_irs_migration.R parses the Total Migration US, same state and different state rows per county and year
- [x] #2 Rows are staged then in Silver, and NY counties match irs_county_totals_2018_2022.csv
- [x] #3 QS4 queries point at the warehouse table, and N11 in NATIONAL_FOLLOWUPS.md notes the staging half is done (the Albany extract stays for the published piece)
- [x] #4 Gate: Dan has reviewed the reconciliation
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Extend the county totals scope through 2023–2024 as approved. Verify the official files and preserve the 2022–2023 series break.
2. Stage both directions and the three domestic totals; inspect keys, suppression, directions, and source labels before Silver.
3. Build Silver and compare 2018–2022 to all 372 Albany extract NY keys using its suppression convention. Verify the QS4 read from the warehouse and update N11 and contracts.
4. Bring the reconciliation to Dan and wait for review before closing.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Staged and inspected 26 directional IRS files, then built Silver with 239,713 unique rows and the 2022–2023 method indicator. All 372 Albany extract keys match the warehouse exactly on returns and exemptions. The QS4 warehouse query returns 81 complete NY CBSA/bucket rows and reproduces Albany net exemptions of -1,491.4 per year. Dan approved the reconciliation on 2026-12-27.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Landed and verified national IRS county in/out totals for destination years 2012–2024, including the two latest releases and the new matching-series indicator. All 372 New York keys matched the Albany 2018–2022 extract exactly. QS4 reads the reviewed warehouse table. PIP-9 owns the N11 net-metric rebuild and frame rerun.
<!-- SECTION:FINAL_SUMMARY:END -->
