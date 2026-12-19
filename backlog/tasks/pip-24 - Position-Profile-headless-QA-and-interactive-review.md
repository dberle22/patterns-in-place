---
id: PIP-24
title: 'Position Profile: headless QA and interactive review'
status: To Do
assignee: []
created_date: '2026-12-15T00:28:23Z'
labels:
  - mdd-program
milestone: m-4
dependencies: []
documentation:
  - metro-deep-dive-program/analyses/position/profile/POSITION_PROFILE_SPEC.md
priority: medium
type: task
project: Intelligence
ordinal: 28000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The Profile notebook is implemented but its headless QA and interactive review are pending (spec status). The ROADMAP asks for this review on New York CBSAs, since the NY series leans on Position outputs. This review is how the Intelligence Framework gets its consumer-side check.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Query-level uniqueness, required-frame and null checks run in headless QA
- [ ] #2 Notebook row counts reconcile with the headless runner for Richmond
- [ ] #3 At least one additional CBSA, a New York one, runs cleanly to verify parameterization
- [ ] #4 The notebook performs no DuckDB writes
- [ ] #5 Dan has reviewed the rendered notebook in the VS Code Marimo view and in marimo edit
- [ ] #6 The spec status is updated
<!-- AC:END -->
