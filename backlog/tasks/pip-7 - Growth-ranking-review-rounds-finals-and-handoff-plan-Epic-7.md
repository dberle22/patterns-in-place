---
id: PIP-7
title: 'Growth ranking: review rounds, finals and handoff (plan Epic 7)'
status: Done
assignee:
  - '@codex'
created_date: '2026-12-15T00:13:16Z'
updated_date: '2027-01-02T16:44:09Z'
labels:
  - mdd-program
milestone: m-0
dependencies:
  - PIP-6
  - PIP-98
documentation:
  - >-
    metro-deep-dive-program/issues/ny_state/rankings_and_analyses/growth/GROWTH_VISUALS_BUILD_PLAN.md
priority: high
type: feature
project: NY Series
ordinal: 11000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Closes the piece out: review rounds, final exports and the handoff to the vault for publishing.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Review rounds are recorded as dated sections, with v2 cells beside v1
- [x] #2 Finals (draft=False) exist for approved exhibits only
- [x] #3 An article edits checklist for Dan (R27) includes the methods note (5a, 5c, 5d, 5e)
- [x] #4 Question bank (K.2, K.6, S6.1) and exhibit bank are updated in the same change
- [x] #5 At publish: the vault repo property is filled and final PNGs are copied to the vault images folder
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Read the vault outline and match its questions to the reviewed draft exhibits. Verify the claims, data windows, and denominators against the print notebook and warehouse.
2. Bring Dan the ordered outline, draft links, and article edits for review. Keep the opener pending while PIP-98 is in Review.
3. After sign-off, record the review, export approved exhibits, and update the banks. Handle the vault handoff at publish.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-28: Used the vault’s Growth Ranking outline as the starting point, inspected the five proposed PNGs, and verified the ACS benchmarks, ranking, county examples, peer gaps, PEP accounting, and revised opener endpoints against the warehouse. Proposed reading order is revised NY–U.S. trend (pending PIP-98 approval), e1 ranking, e2 labeled county map, e3 peers, and e4 components. Brought the outline, edits, and methods notes to Dan for review. Final exports, bank updates, and vault handoff await sign-off.

2026-12-29: At Dan’s request, expanded his revised outline in Obsidian while preserving his section order. Added verified findings, exhibit placements, a possible Series Intro history callback, a peer benchmark counterargument, and methods notes. PIP-98 is Done and its revised opener is approved. Final export and publishing handoff remain outside this outline edit.

2026-12-30: Reviewed Dan’s first article draft and saved a separate suggested revision in the vault drafts folder. Kept his section order and omission of Peer Markets, strengthened the local examples and historical context, and clarified the ACS and PEP windows. Verified that the original draft is unchanged. The suggested revision reuses the draft’s exhibit references.

2026-12-31: Saved a second suggested article revision in Obsidian with sourced Kiryas Joel and Albany migration context, a matched-window 50-state domestic migration comparison, and four Substack footers placed under their exhibits. Verified that Dan’s working draft is unchanged.

Updated Suggested Revision 2 after Dan’s editorial feedback. Restored his opening questions and Downstate phrasing, consolidated the state population paragraph, shortened the Kiryas Joel and Albany context, and returned the conclusion to statewide change. Verified that his working draft was unchanged.

2026-12-31: Reviewed Suggested Revision 2 and saved a marked-up working copy in the vault drafts folder. It adds an up-front explanation of why ACS and PEP totals show growth while PEP components show a loss, moves Downstate ahead of Migration, and adds the Downstate vs Rest of State component split. Verified that the existing drafts are unchanged. Structure and discussion points await Dan's review.

2027-01-02: Dan published the article and asked for the closeout. The five published charts match the repo PNGs by checksum. Exported the four growth exhibits as final PNG and SVG, and left the unused peer comparison (e3) as a draft. Recorded the review, regional component split and article checklist in the plan, updated both banks and the entry docs, filled the vault properties, and copied five PNGs to the vault images folder.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Published 'Which New York Metros Are Growing?' on Substack on 2027-01-02 (https://danberle.substack.com/p/which-new-york-metros-are-growing). The four growth exhibits are final in output/ as PNG and SVG; the fifth chart is reused from the Series Intro. Finals match the published images byte for byte, and GROWTH_VISUALS.py passes marimo check --strict and a full headless run with every draft unchanged. The build plan records the review, the article checklist and the Downstate vs Rest of State component split. Question Bank, Exhibit Bank, repo context and STATUS.md are updated, and the vault has the article properties and final PNGs. The peer comparison (e3, K.6) was left out of the article and stays open for a later piece. Caveat for reuse: most of the July 2020 revision was Downstate, so the 99.7% share depends on the adjusted totals.
<!-- SECTION:FINAL_SUMMARY:END -->
