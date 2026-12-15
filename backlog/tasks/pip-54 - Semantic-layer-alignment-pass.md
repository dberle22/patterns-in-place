---
id: PIP-54
title: Semantic layer alignment pass
status: To Do
assignee: []
created_date: '2026-12-15T01:49:14Z'
labels:
  - foundations
  - publisher
dependencies: []
documentation:
  - foundations/ROADMAP.md
  - docs/ROADMAP.md
priority: low
type: task
project: Foundations
ordinal: 58000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The semantic layer is what the question engine (Chart a Day questions now, the chatbot later) and the public Area Explorer query through. Its catalogs predate the calibrated KPI sets, so questions can reach low-variance or misnamed metrics. The ROADMAP holds this until a consumer pulls it, and the chatbot's catalog wiring (CH-0) is that consumer.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Low-variance metrics are pruned from theme_catalog.yml
- [ ] #2 metric_catalog.yml is checked against the calibrated KPI sets
- [ ] #3 An end-to-end question test runs from question to SQL to result
<!-- AC:END -->
