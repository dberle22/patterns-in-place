---
id: PIP-97
title: 'NY Series: save the marimo browser launcher'
status: Done
assignee:
  - '@codex'
created_date: '2026-12-28T10:59:07Z'
updated_date: '2026-12-28T11:00:30Z'
labels:
  - mdd-program
milestone: m-0
dependencies: []
type: chore
project: NY Series
ordinal: 103000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Save the verified uv command so NY Series notebooks can be launched from the terminal across sessions.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The repo launcher opens a supplied notebook with marimo edit under the locked NY Series uv project.
- [x] #2 The NY Series README documents launch and shutdown.
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
Add the launcher and document it. Verify the shell syntax and marimo command dispatch.
<!-- SECTION:PLAN:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Saved the locked NY Series marimo browser command as scripts/start_ny_notebook.sh and documented notebook selection and Ctrl+C shutdown. Verified the launcher served the growth notebook on loopback and stopped on SIGINT.
<!-- SECTION:FINAL_SUMMARY:END -->
