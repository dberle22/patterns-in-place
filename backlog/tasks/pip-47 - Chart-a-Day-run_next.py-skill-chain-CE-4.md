---
id: PIP-47
title: 'Chart a Day: run_next.py skill chain (CE-4)'
status: To Do
assignee: []
created_date: '2026-12-15T00:28:29Z'
labels:
  - publisher
milestone: m-7
dependencies:
  - PIP-46
documentation:
  - publisher/PUBLISHER_ROADMAP.md
priority: medium
type: feature
project: Chart a Day
ordinal: 51000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Today run_next.py only shows status, the next question and notes; every run so far was done step by step by hand. The runner turns a ready question into a full artifact set in one command.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 run_skill_chain() runs the SQL, chart and social steps for a backlog entry and writes output/{q_id}/
- [ ] #2 The SQL step saves result.sql and result.csv, the chart step renders chart_py.png through the chart bridge, and the social step saves post.md plus platform variants only when they differ
- [ ] #3 question.md is written, a partial MANUAL_RUN_LOG.md entry marks R parity not_reviewed, and status is set to ran without implying parity
- [ ] #4 An artifact completeness check verifies question.md, result.sql, result.csv, chart_py.png and post.md
- [ ] #5 --dry-run prints the question and steps without calling Claude or writing files
- [ ] #6 A separate reviewer step renders chart_r.png, compares it with chart_py.png and records the parity verdict
- [ ] #7 The runner is tested end to end on q004
<!-- AC:END -->
