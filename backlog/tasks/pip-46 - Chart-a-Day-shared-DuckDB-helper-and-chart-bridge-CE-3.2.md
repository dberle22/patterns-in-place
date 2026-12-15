---
id: PIP-46
title: 'Chart a Day: shared DuckDB helper and chart bridge (CE-3.2)'
status: To Do
assignee: []
created_date: '2026-12-15T00:28:29Z'
labels:
  - publisher
milestone: m-7
dependencies: []
documentation:
  - publisher/PUBLISHER_ROADMAP.md
priority: medium
type: feature
project: Chart a Day
ordinal: 50000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The runner needs one Python seam from a result table to a rendered chart. Building it also completes chart_engine_py Phase 6, and the chatbot can later swap its R bridge for the same seam.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 publisher/shared/ exists as a package
- [ ] #2 publisher/shared/db.py provides get_connection(read_only=True), reading the DB path from the environment
- [ ] #3 publisher/shared/chart_bridge.py exposes render_chart() with BenchmarkConfig support when a benchmark is given and OutputConfig that always saves to output_path with Theme.default()
- [ ] #4 A smoke test renders q003/result.csv through render_chart() and confirms the PNG is written
<!-- AC:END -->
