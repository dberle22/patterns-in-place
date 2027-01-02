---
id: PIP-89
title: 'Audience: profiles, home page and follow lists'
status: To Do
assignee:
  - '@dan'
created_date: '2026-12-28T10:46:57Z'
updated_date: '2027-01-02T16:52:29Z'
labels:
  - publisher
milestone: m-14
dependencies:
  - PIP-86
documentation:
  - docs/strategy/AUDIENCE_PLAN.md
  - docs/strategy/OUTREACH_TRACKER.md
priority: high
type: chore
project: Chart a Day
ordinal: 95000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Readers who click through from a chart land on a profile or on Substack, and both should send them to the Substack. Nobody follows target accounts yet, so there is nobody to reply to. pip-41 covers the X and Bluesky handle, bio and posting time; this covers the Substack side and the follow lists. Decided 2026-12-28 (pip-86): Dan posts under his own name. On Bluesky, start by following accounts (starter packs, the RePEc list); pin feeds such as #rstats or data viz feeds after that.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The Substack about page and welcome email describe Patterns in Place and what a subscriber gets
- [ ] #2 X and Bluesky each have a pinned post that links the Substack
- [ ] #3 An X list of 20 to 30 urban econ, housing and NY accounts exists
- [ ] #4 The Bluesky account follows from at least one urban economics or urbanism starter pack and the RePEc housing economists list
- [ ] #5 Dan recommends 3 to 5 Substacks he reads in urban econ, housing or New York
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-29: Dan's call: hold the starter-pack and RePEc follows until the Bluesky profile has a pinned post and 2-3 charts (week of 2027-01-05), because each follow notifies the account owner and an empty profile looks like spam. Follow in batches over that week. Building the X list can happen now: being added to a list sends no notification.

Correction: make the X list private, so nobody is notified when added.

2026-12-29: AUDIENCE_PLAN.md section 6 now holds both lists: a 30-account private X reply list (handles from memory, for Dan to confirm as he adds them; X blocks automated checks) and the Bluesky starter packs, RePEc page, feeds and a public reply list. AC 3 is checked when Dan has built the X list on X.

2027-01-02: Moved the X reply list out of AUDIENCE_PLAN.md and into Dan's vault (patterns_in_place/X Reply List.md), because this repo is public. Section 6 now describes the list without naming accounts. The Bluesky section is unchanged.
<!-- SECTION:NOTES:END -->
