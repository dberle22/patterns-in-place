---
id: PIP-31
title: 'Explanation Q1: deep dive on overheating composites (plan Epic 10)'
status: To Do
assignee: []
created_date: '2026-12-15T00:28:25Z'
labels:
  - mdd-program
milestone: m-5
dependencies: []
documentation:
  - >-
    metro-deep-dive-program/analyses/explanation/q1_supply_or_demand/EXPLANATION_Q1_SUPPLY_OR_DEMAND_BUILD_PLAN.md
priority: medium
type: spike
project: Deep Dive Program
ordinal: 35000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Q1's notebook build and foundational validation are complete, but it hasn't decided whether to adopt a standard overheating index. That decision shapes what Q1 can publish and what the Housing satellite reuses.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Component-led diagnosis, the equal-weight four-family composite, two scenario-weight composites and the momentum-versus-supply matrix are compared
- [ ] #2 Ranking stability under reasonable metric, weight and threshold changes is tested
- [ ] #3 Candidate outputs are compared with the publisher overheating mart as an external benchmark, without inheriting its formula
- [ ] #4 The spec records an evidence-backed decision: a standard index and its scope, a nonstandard exploratory rank, or component-led diagnosis only
<!-- AC:END -->
