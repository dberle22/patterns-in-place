---
id: PIP-6
title: 'Growth ranking: exhibit selection and print build (plan Epic 6)'
status: Done
assignee:
  - '@codex'
created_date: '2026-12-15T00:13:16Z'
updated_date: '2026-12-29T02:17:26Z'
labels:
  - mdd-program
milestone: m-0
dependencies:
  - PIP-1
  - PIP-2
  - PIP-3
  - PIP-5
documentation:
  - >-
    metro-deep-dive-program/issues/ny_state/rankings_and_analyses/growth/GROWTH_VISUALS_BUILD_PLAN.md
  - metro-deep-dive-program/issues/VISUALS_BUILD_RULES.md
priority: high
type: feature
project: NY Series
ordinal: 10000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Turns the explored views into print exhibits for the piece (provisionally e1 to e4 in the plan), sized for a lighter piece (E16).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Phase 2 gate: Dan has picked the view for each claim and the plan's exhibit table is filled
- [x] #2 Open decision 8 (whether to roll to the ACS 2021 to 2025 release) is settled
- [x] #3 GROWTH_VISUALS.py exists and queries are promoted (moved, not copied)
- [x] #4 Each exhibit is built one at a time: data cell with asserts, settings cell, draw cell, marimo check, headless run, PNG reviewed
- [x] #5 Gate: Dan has reviewed each draft
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Prepare the exhibit-selection review from the approved QS1–QS4 reads. Verify the Census release date and present the ACS window and peer definition for Dan’s decision.
2. After selection approval, record the chosen exhibits and ACS window in the build plan. Build the approved exhibits one at a time in GROWTH_VISUALS.py, reusing the exploration queries and moving shared preparation into one implementation.
3. For each draft, assert the claims, run marimo check and the full visuals notebook headless, inspect the exported PNG, and bring it to Dan before starting the next exhibit unless he requests a batch.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Choose the peer definition for print during exhibit selection. Dan approved the QS3 exploration and closed PIP-2 on 2026-12-28 before selecting a print definition.

Prepared the Phase 2 review on 2026-12-28. The build plan records a three-exhibit proposal, the size-and-region peer recommendation, and the proposed decision to keep the reviewed ACS endpoints. Census schedules the 2021–25 five-year release for January 21, 2027. Awaiting Dan’s exhibit and ACS window choices before the first print draft.

Recorded Dan’s editorial feedback on 2026-12-28. Prepared exploration previews of a New York–US population trend and metro components through July 2025. The reviewed ACS endpoints, final peer treatment, and two proposed print changes remain at the selection gate.

Dan approved starting the print build on 2026-12-28. Recorded the selected ranked dots, county map with CBSA overlay, Watertown and Buffalo peer examples, PEP components through July 2025 and compact NY–US opener. Locked the 2010–14 and 2020–24 ACS endpoints. Built the e1 ranked-dot draft in GROWTH_VISUALS.py and moved shared query preparation to growth_common.py, imported by both notebooks. Strict marimo checks and both headless runs passed. Inspected the 1456 × 1800 PNG. Awaiting Dan’s review of e1 before starting the county map.

Dan approved the e1 print draft on 2026-12-28. Built e2 using the shared county and CBSA joins with a zero-centered county growth scale, 27 clipped CBSA boundaries and four county callouts. Verified all 62 county rates and 124 endpoint observations, all 27 drawable areas, and the regional and callout claims. Both notebooks passed strict marimo checks and full headless runs. Inspected the 1456 × 1350 draft PNG. Awaiting Dan’s e2 review before building the peer examples.

Dan liked e2 and requested Albany, New York City, Buffalo and Rochester name tags. Added and inspected a second draft beside the original, with each label anchored inside the correct 2023 CBSA. Strict marimo check and the headless visuals notebook passed. The labeled draft is ready for review.

Dan approved the labeled county map on 2026-12-28 and requested the next charts together. Built and verified e3 (Watertown and Buffalo peer medians), e4 (PEP components, July 2012–July 2025), and the compact New York–U.S. opener in order. Moved the peer and PEP query preparation into growth_common.py and added the national PEP stock query for the opener. The complete print and exploration notebooks passed strict marimo checks and full headless runs, and all three new PNGs were rendered at 1456 pixels wide and inspected. Awaiting Dan’s review of the three drafts.

Dan approved the peer, components and opener drafts on 2026-12-28. The build plan records the approval and flags Census intercensal population totals as an option for the opener during PIP-7 final review.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Built, verified and reviewed all five Growth Ranking print drafts. The selected exhibits are the ACS ranking, labeled county map, Buffalo and Watertown peer panels, PEP components through July 2025, and New York–U.S. PEP opener. Both notebooks passed strict marimo checks and full headless runs, and all exported PNGs were inspected. Dan approved the drafts. Final exports and handoff are tracked in PIP-7.
<!-- SECTION:FINAL_SUMMARY:END -->
