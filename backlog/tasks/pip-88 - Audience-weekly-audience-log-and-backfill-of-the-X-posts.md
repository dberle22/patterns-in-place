---
id: PIP-88
title: 'Audience: weekly audience log and backfill of the X posts'
status: To Do
assignee: []
created_date: '2026-12-28T10:46:57Z'
updated_date: '2026-12-29T02:11:31Z'
labels:
  - publisher
milestone: m-14
dependencies: []
references:
  - publisher/chart_a_day/MANUAL_RUN_LOG.md
documentation:
  - docs/strategy/AUDIENCE_PLAN.md
priority: high
type: chore
project: Chart a Day
ordinal: 94000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Without numbers from week one, the week-4, week-8 and week-12 checkpoints in the audience plan can't say what worked. pip-43 is the per-post engagement log, tied to the runner. This is the simpler weekly row the plan asks for, and it can start by hand now. It also fixes the records gap: STATUS.md and pip-44 say nothing has been posted, but about 10 charts are on X.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A log file exists with one row per week: posts shipped against plan, Substack subscribers (total and new by source), X and Bluesky followers, best post of the week, replies made, Zenodo views and downloads, GitHub stars and traffic
- [ ] #2 The X posts kept in pip-87's review are recorded with date, chart and URL and count toward the Phase 1 total; removed ones are noted as removed
- [ ] #3 STATUS.md's publisher row and pip-44's description no longer say nothing has been posted
- [ ] #4 The first weekly row is filled in, as the baseline
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-28: the X review happened in pip-87. Of 12 posts, 8 were deleted; none count toward the Phase 1 total, which starts at 0 the week of 2027-01-05. The Jul 14 DC income post stays up as history. When the log file is created, record the 12 posts as pre-plan history (date, topic, verdict) so the record is complete; post URLs are not recoverable by Claude because X blocks automated reads.
<!-- SECTION:NOTES:END -->
