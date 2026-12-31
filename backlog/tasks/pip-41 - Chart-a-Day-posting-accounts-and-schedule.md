---
id: PIP-41
title: 'Chart a Day: posting accounts and schedule'
status: Done
assignee:
  - '@dan'
created_date: '2026-12-15T00:28:28Z'
updated_date: '2026-12-29T12:25:37Z'
labels:
  - publisher
milestone: m-6
dependencies: []
documentation:
  - publisher/PUBLISHER_ROADMAP.md
  - docs/strategy/PUBLISHING.md
priority: high
type: chore
project: Chart a Day
ordinal: 45000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Posts need a destination before anything goes out. These are the Track CE non-technical items that gate the first posts. Decided 2026-12-28 (pip-86): Dan posts under his own name with Patterns in Place in the bio, and Bluesky starts now alongside X rather than after the X launch. Dan asked for the Bluesky setup to be a guided walkthrough with Claude, step by step.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The X account handle and bio are final, under Dan's name with Patterns in Place in the bio
- [x] #2 Claude has walked Dan through creating the Bluesky account: handle (custom domain or bsky.social), display name, bio matching X, avatar, and how starter packs, fosllows and feeds work
- [x] #3 The Bluesky account is live with the same bio as X
- [x] #4 A posting time is set (weekday mornings ET is the baseline, adjusted from early engagement data)
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Claude walks Dan through Bluesky setup and the matching X bio (2026-12-28 session)
2. Dan creates the account, sets the bio on both, and picks the posting time
3. Check ACs 1, 3 and 4 once Dan confirms
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-28: walkthrough given in session: handle (dberle22.bsky.social to match X, custom domain later), display name Dan Berle, one bio under 160 chars for both, same avatar as X, alt text on every chart, starter packs then feeds. Proposed posting time: Mon/Wed/Fri around 8:30 am ET, both platforms at once. Dan sets up the account himself; ACs 1, 3 and 4 wait on him.

2026-12-29: Dan set up X and Bluesky himself under his own name. Bio on both: 'US metro and NY State analysis by night. Data Infra by day.' It doesn't name Patterns in Place or link the Substack, so the pinned post (pip-89) carries the link. Posting time: Mon, Wed, Thu at 8:30 am ET on both, recorded in AUDIENCE_PLAN.md, PUBLISHING.md and pip-90.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Posting accounts are ready: X and Bluesky, both under Dan Berle, with the same bio, set up by Dan after a guided walkthrough. Posting time set to Mon, Wed and Thu at 8:30 am ET on both platforms, to be adjusted from early engagement data; recorded in AUDIENCE_PLAN.md, PUBLISHING.md and pip-90. Follow-up: the bio doesn't link the Substack, so pip-89's pinned post carries the link.
<!-- SECTION:FINAL_SUMMARY:END -->
