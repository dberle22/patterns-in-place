---
id: PIP-2
title: 'Growth ranking: peers, K.6 (plan Epic 2)'
status: Done
assignee:
  - '@codex'
created_date: '2026-12-15T00:13:14Z'
updated_date: '2026-12-28T11:00:30Z'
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
- [x] #1 The size and region group (size bands and region rule) is defined and written in the notebook, with the threshold stated for the text (R15)
- [x] #2 sql/growth_peer_gap.sql returns one block per peer definition
- [x] #3 Views 3a to 3e are built
- [x] #4 Gap agreement across the three definitions is checked and gaps that flip sign are flagged
- [x] #5 Dated QS3 reads are written
- [ ] #6 Gate: Dan has picked the definition that prints and confirmed the reads
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Compare each NY metro against its existing cross-frame and character top ten and against other metros in the same Census region and 2014 population band (<250k, 250k–<500k, 500k–<1m, 1m+). Verify membership, grant missing coverage explicit rows, and check medians and gaps.
2. Build QS3 views 3a–3e, compare signs across definitions, reuse the governed peer list for examples, and verify the notebook and charts.
3. Record dated reads and present the three comparisons for Dan to select a definition and confirm the reads.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-24: Built QS3 views 3a–3e and verified assignment counts, usable counts, medians and gaps independently for all 39 rows. Both frame definitions cover 12 NY metros. The size-and-region definition covers all 13 with groups of 5–19. Eight metros trail all three medians, four flip sign, and Elmira has no frame comparison. Marimo check, headless execution, HTML export and visual inspection of both peer charts passed. Dan’s choice of print definition and confirmation of the dated reads are pending.

2026-12-28: Replaced the unsupported marimo notebook width with full. Verified the width against marimo’s enum, ran marimo check, and reran the QS1 and QS3 checks successfully.

2026-12-28: Dan approved the notebook and requested closure. The choice of peer definition for print remains open under PIP-6.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Built and verified all five QS3 views and 39 comparison rows. Eight of 12 metros with all three comparisons trailed every median, and four flipped signs. Dan approved the notebook and requested closure on 2026-12-28. The print definition is carried into exhibit selection under PIP-6.
<!-- SECTION:FINAL_SUMMARY:END -->
