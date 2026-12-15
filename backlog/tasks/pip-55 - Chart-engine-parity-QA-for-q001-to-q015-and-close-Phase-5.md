---
id: PIP-55
title: 'Chart engine: parity QA for q001 to q015 and close Phase 5'
status: To Do
assignee: []
created_date: '2026-12-15T01:49:14Z'
labels:
  - publisher
  - foundations
milestone: m-6
dependencies: []
references:
  - publisher/chart_a_day/MANUAL_RUN_LOG.md
  - publisher/docs/chart_engine_py_handoff_sprint.md
documentation:
  - foundations/visual_library/chart_engine_py/PLAN.md
priority: medium
type: task
project: Chart a Day
ordinal: 59000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The Chart a Day manual runs are the chart engine's Phase 5. q016 to q028 have had the parity QA loop; q001 to q015 haven't. Phase 5 can't close until Python charts pass visual review, and the posts in pip-44 depend on that quality. The July handoff sprint doc was overtaken by these runs a day after it was written.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 q001 to q015 have been through the parity QA loop, with verdicts in MANUAL_RUN_LOG.md
- [ ] #2 Analytical or visual drift found in QA is logged as refinement work, not as reopened parity work
- [ ] #3 Python charts match the content's visual hypothesis and the R reference closely enough to be parity candidates, with benchmarks, axis labels, captions and formatting acceptable
- [ ] #4 The run log says which fixes belong in chart_engine_py and which in the Chart a Day prompts and reviewer instructions
- [ ] #5 PLAN.md marks Phase 5 complete
- [ ] #6 publisher/docs/chart_engine_py_handoff_sprint.md is archived as superseded, following docs/CONVENTIONS.md
<!-- AC:END -->
