---
id: PIP-2
title: 'Growth ranking: peers, K.6 (plan Epic 2)'
status: To Do
assignee: []
created_date: '2026-12-15T00:13:14Z'
updated_date: '2026-12-15T00:24:33Z'
labels:
  - mdd-program
milestone: m-0
dependencies:
  - PIP-1
documentation:
  - >-
    metro-deep-dive-program/issues/ny_state/rankings_and_analyses/growth/GROWTH_VISUALS_BUILD_PLAN.md
priority: high
type: feature
project: NY Series
ordinal: 2000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The title question's second half: which NY metros are beating or trailing places like them (QS3). Dan chose to explore all three peer definitions (cross frame, character frame, size and region group). Peer marts cover only 14 of 27 NY CBSAs and every frame includes a growth or migration input (plan findings 7 and 8), so gaps can be pulled toward zero. Micros get no peer comparison.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The size and region group (size bands and region rule) is defined and written in the notebook, with the threshold stated for the text (R15)
- [ ] #2 sql/growth_peer_gap.sql returns one block per peer definition
- [ ] #3 Views 3a to 3e are built
- [ ] #4 Gap agreement across the three definitions is checked and gaps that flip sign are flagged
- [ ] #5 Dated QS3 reads are written
- [ ] #6 Gate: Dan has picked the definition that prints and confirmed the reads
<!-- AC:END -->
