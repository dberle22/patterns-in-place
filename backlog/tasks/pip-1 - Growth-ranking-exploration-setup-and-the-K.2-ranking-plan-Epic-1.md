---
id: PIP-1
title: 'Growth ranking: exploration setup and the K.2 ranking (plan Epic 1)'
status: In Progress
assignee:
  - '@codex'
created_date: '2026-12-15T00:13:14Z'
updated_date: '2026-12-24T22:01:24Z'
labels:
  - mdd-program
milestone: m-0
dependencies: []
documentation:
  - >-
    metro-deep-dive-program/issues/ny_state/rankings_and_analyses/growth/GROWTH_VISUALS_BUILD_PLAN.md
  - metro-deep-dive-program/issues/ny_state/upstate_downstate_repo_context.md
priority: high
type: feature
project: NY Series
ordinal: 1000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The growth ranking is the current first task of the New York series. It answers the title question's first half: which of the 27 NY CBSAs grew over the past decade and how fast (QS1, plus the QS5 method numbers). The Phase 0 probe (plan, Findings) gives draft numbers to check against. Epics 1 and 4 can start in parallel.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 sql/growth_cbsa.sql, sql/growth_benchmarks.sql and sql/growth_national_cbsa.sql exist in the growth folder with __NAME__ placeholders (R8)
- [ ] #2 GROWTH_EXPLORATION.py skeleton exists: setup, connection, helpers and a QS1 section
- [ ] #3 Check table passes: 27 CBSAs present (13 metros, 14 micros), published totals match the county rollup, NY State and US rates match the probe
- [ ] #4 Views 1a to 1e are built, with the about flat flag
- [ ] #5 5a window comparison and 5d NYC footnote numbers are computed
- [ ] #6 Dated QS1 reads are in the notebook and in the plan's Question sets section
- [ ] #7 Gate: Dan has reviewed the ranking and reads
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Query ACS 2014 and 2024 using 2023 CBSA membership and the Series Intro Downstate seed. Check all NY CBSA totals against county sums and compare state and US rates with Phase 0.
2. Build views 1a–1e plus the 5a and 5d method checks in marimo. Run notebook validation and verify outputs.
3. Record dated QS1 findings and bring the ranking to Dan for review.
<!-- SECTION:PLAN:END -->
