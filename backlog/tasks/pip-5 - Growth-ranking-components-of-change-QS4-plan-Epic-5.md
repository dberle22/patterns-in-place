---
id: PIP-5
title: 'Growth ranking: components of change, QS4 (plan Epic 5)'
status: To Do
assignee: []
created_date: '2026-12-15T00:13:16Z'
updated_date: '2026-12-15T00:24:34Z'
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
- [ ] #1 sql/growth_components.sql, sql/growth_annual.sql and sql/growth_nativity.sql exist
- [ ] #2 Views 4a to 4e and 1f are built
- [ ] #3 5e (PEP vs ACS change by CBSA) and 5b (significance with MOEs) are computed
- [ ] #4 Dated QS4 reads are written
- [ ] #5 Gate: Dan has reviewed the reads
<!-- AC:END -->
