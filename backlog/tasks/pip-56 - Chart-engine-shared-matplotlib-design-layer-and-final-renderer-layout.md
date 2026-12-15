---
id: PIP-56
title: 'Chart engine: shared matplotlib design layer and final renderer layout'
status: To Do
assignee: []
created_date: '2026-12-15T01:49:14Z'
labels:
  - foundations
dependencies: []
documentation:
  - foundations/visual_library/chart_engine_py/PLAN.md
priority: low
type: feature
project: Foundations
ordinal: 60000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Phase 3 gave every chart type a Python renderer, but the plan's long-term direction is matplotlib with shared visual classes rather than per-chart tuning, and the final folder layout never landed. Doing this before more chart families migrate avoids reworking them.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The renderer folder structure (prep/, charts/, geo/) exists, bar and line renderers are moved into charts/, and registry.py points at the final layout
- [ ] #2 Shared Altair (transitional) and matplotlib/geopandas helper modules exist
- [ ] #3 Reusable visual helpers cover layout presets, semantic color tokens, typography and caption hierarchy, legend placement, annotation and label behavior, and map framing
- [ ] #4 A migration order for the Altair-backed charts is chosen, with which are acceptable temporary chatbot renderers
<!-- AC:END -->
