---
id: PIP-4.3
title: >-
  Growth ranking: IRS county totals into foundations, staging half of N11 (plan
  Epic 4c)
status: To Do
assignee: []
created_date: '2026-12-15T00:13:15Z'
updated_date: '2026-12-15T00:24:34Z'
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
- [ ] #1 get_irs_migration.R parses the Total Migration US, same state and different state rows per county and year
- [ ] #2 Rows are staged then in Silver, and NY counties match irs_county_totals_2018_2022.csv
- [ ] #3 QS4 queries point at the warehouse table, and N11 in NATIONAL_FOLLOWUPS.md notes the staging half is done (the Albany extract stays for the published piece)
- [ ] #4 Gate: Dan has reviewed the reconciliation
<!-- AC:END -->
