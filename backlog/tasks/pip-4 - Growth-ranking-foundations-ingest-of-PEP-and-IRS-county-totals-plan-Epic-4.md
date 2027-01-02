---
id: PIP-4
title: 'Growth ranking: foundations ingest of PEP and IRS county totals (plan Epic 4)'
status: Done
assignee:
  - '@codex'
created_date: '2026-12-15T00:13:15Z'
updated_date: '2026-12-27T15:58:29Z'
labels:
  - mdd-program
  - foundations
milestone: m-0
dependencies: []
documentation:
  - >-
    metro-deep-dive-program/issues/ny_state/rankings_and_analyses/growth/GROWTH_VISUALS_BUILD_PLAN.md
  - foundations/ROADMAP.md
  - foundations/etl/PEP_COMPONENTS_SPEC.md
priority: high
type: feature
project: NY Series
ordinal: 4000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Adds reusable national PEP components and published IRS county totals for QS4. The PEP workflow uses sequential staging, Silver and Gold writes. IRS totals land through destination filing year 2024 with the method change recorded. PIP-4.4 verifies coverage and records the approved use of existing ACS 5-year population and nativity.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All four subtasks (spec, PEP components, IRS county totals, and ACS scope and coverage review) are Done
- [x] #2 Open decisions 7 (IRS totals in this epic), 9 (PEP vintage and window) and 10 (ACS 1 year scope) are settled and recorded in the plan's Locked decisions
<!-- AC:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Completed all four subtasks and recorded all three scope decisions in the locked build plan. PEP V2020/V2025 covers all 27 NY CBSAs on 2023 boundaries. National IRS county totals extend through 2023–2024 with the method break flagged and exactly match all 372 Albany reference keys in 2018–2022. Dan approved PEP for annual views and existing ACS 5-year for endpoint estimates. Deferred ACS 1-year nativity and B01003 MOEs, with the descriptive about-flat rule recorded in PIP-5.
<!-- SECTION:FINAL_SUMMARY:END -->
