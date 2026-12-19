---
id: PIP-48
title: 'Chart a Day: reviewer and engagement tabs in the Streamlit app (CE-6, CE-7.5)'
status: To Do
assignee: []
created_date: '2026-12-15T00:28:29Z'
labels:
  - publisher
milestone: m-7
dependencies:
  - PIP-47
  - PIP-43
documentation:
  - publisher/PUBLISHER_ROADMAP.md
priority: low
type: feature
project: Chart a Day
ordinal: 52000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Reviewing chart output and copy by opening folders is slow once posting is steady. A tab in the existing Streamlit app makes review, editing and approval one screen.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A Chart Engine tab lists ran and reviewed questions, shows chart_py.png (with chart_r.png side by side when it exists) and the editable post copy
- [ ] #2 Save writes edits back to post.md and edited platform files; Approve sets status reviewed; Reject resets to ready after a second confirming click
- [ ] #3 A sidebar shows counts by status
- [ ] #4 An Engagement tab shows the engagement log sorted by posted_at with a likes-by-question bar chart
- [ ] #5 Both tabs are tested locally with real backlog entries
<!-- AC:END -->
