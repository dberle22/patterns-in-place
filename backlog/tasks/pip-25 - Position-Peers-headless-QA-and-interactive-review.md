---
id: PIP-25
title: 'Position Peers: headless QA and interactive review'
status: To Do
assignee: []
created_date: '2026-12-15T00:28:24Z'
labels:
  - mdd-program
milestone: m-4
dependencies: []
documentation:
  - metro-deep-dive-program/analyses/position/peers/POSITION_PEERS_SPEC.md
priority: medium
type: task
project: Intelligence
ordinal: 29000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The Peers notebook is implemented but its headless QA and interactive review are pending. The growth ranking (pip-2) and Albany pieces print peer lists, so peer correctness matters for published work. The ROADMAP asks for this review on New York CBSAs.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 queries/peer_overlap_summary.sql exists, with no synthetic composite score
- [ ] #2 Rank, self-peer, duplicate and null checks run in headless QA
- [ ] #3 Notebook peer counts and ordering reconcile with the headless runner for Richmond
- [ ] #4 At least one additional CBSA, a New York one, and one frame-specific peer lens run cleanly
- [ ] #5 Every displayed peer traces to a promoted engine field
- [ ] #6 The notebook performs no DuckDB writes
- [ ] #7 Dan has reviewed the rendered notebook in the VS Code Marimo view and in marimo edit
- [ ] #8 The spec status is updated
<!-- AC:END -->
