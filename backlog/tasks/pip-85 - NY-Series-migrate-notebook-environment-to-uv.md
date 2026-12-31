---
id: PIP-85
title: 'NY Series: migrate notebook environment to uv'
status: Done
assignee:
  - '@codex'
created_date: '2026-12-28T10:36:12Z'
updated_date: '2026-12-28T10:48:21Z'
labels:
  - mdd-program
milestone: m-0
dependencies: []
type: chore
project: NY Series
ordinal: 91000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Provide a reproducible workspace interpreter for the NY Series notebooks. The growth review is blocked on selecting a usable IDE kernel.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 NY Series project metadata and lockfile rebuild the workspace interpreter through uv sync --locked.
- [x] #2 Marimo checks and the growth notebook's warehouse checks pass using the locked interpreter.
- [x] #3 Repo docs give the setup command and IDE interpreter path.
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
Define and lock the NY Series dependencies. Sync a workspace interpreter, verify the growth notebook and its warehouse checks, and document the IDE setup.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-28: VS Code defaults discover root and one-level-deep .venv directories. Added the nested NY Series path in the gitignored local workspace settings and documented environment refresh. The installed interpreter and settings were verified on disk. VS Code UI access timed out before verifying the picker.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added the NY Series uv project and lockfile and created its Python 3.12 workspace kernel. A locked sync, marimo check, and the headless growth notebook passed, including 27 ranking rows and 39 peer comparisons. Documented interpreter selection and warehouse configuration. Albany end-to-end verification requires its local POI output, which is absent on this checkout.
<!-- SECTION:FINAL_SUMMARY:END -->
