---
id: PIP-44
title: 'Chart a Day: first 5 posts end to end (CE-5)'
status: To Do
assignee: []
created_date: '2026-12-15T00:28:28Z'
labels:
  - publisher
milestone: m-6
dependencies:
  - PIP-41
  - PIP-42
  - PIP-43
references:
  - publisher/chart_a_day/MANUAL_RUN_LOG.md
documentation:
  - publisher/PUBLISHER_ROADMAP.md
priority: high
type: task
project: Chart a Day
ordinal: 48000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
28 questions have run manually (q001 to q028) but nothing has posted. The roadmap's CE-5 runs these through the runner (CE-4), which isn't built. Running them manually instead lets posting restart without waiting on the runner; confirm that order with Dan.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Five questions are run, mixing NY series entries and national ones across at least three templates, by the runner or manually
- [ ] #2 For each run, the Python and R charts and the social copy are reviewed and a verdict is written in MANUAL_RUN_LOG.md
- [ ] #3 Charts that failed or rendered poorly are fixed in chart_request.md or chart_engine_py, with the cause noted
- [ ] #4 Social copy for the best three is edited to post-ready quality: factual errors fixed, hook tightened, within the character limit
- [ ] #5 backlog.yaml statuses are updated: reviewed for post-ready questions, notes explaining any blocked ones
- [ ] #6 chart_a_day/skills/ITERATION_LOG.md has one section per skill on what changed and why
- [ ] #7 Dan has posted the approved posts, their status is posted, and each post is in the engagement log
<!-- AC:END -->
