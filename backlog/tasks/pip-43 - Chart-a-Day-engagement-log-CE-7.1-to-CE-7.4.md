---
id: PIP-43
title: 'Chart a Day: engagement log (CE-7.1 to CE-7.4)'
status: To Do
assignee: []
created_date: '2026-12-15T00:28:28Z'
labels:
  - publisher
milestone: m-6
dependencies: []
documentation:
  - publisher/PUBLISHER_ROADMAP.md
priority: medium
type: feature
project: Chart a Day
ordinal: 47000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The roadmap says to set up engagement tracking before the first posts, so there's data from day one. Later format and automation decisions (CE-8, CE-9) depend on it.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 chart_a_day/engagement_log.yaml exists, starting as an empty list
- [ ] #2 Its schema is documented in the file header: q_id, posted_at, platform, post_url, likes, replies, reposts, follows_gained, notes
- [ ] #3 run_next.py --log-engagement appends an entry from command-line arguments
- [ ] #4 run_next.py --status prints average likes and total posts per platform when the log has entries
<!-- AC:END -->
