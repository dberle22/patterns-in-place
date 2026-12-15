---
id: PIP-59
title: 'Chatbot: wire the theme, intelligence and question catalogs (CH-0)'
status: To Do
assignee: []
created_date: '2026-12-15T01:49:15Z'
labels:
  - publisher
  - paused
dependencies: []
documentation:
  - publisher/PUBLISHER_ROADMAP.md
  - docs/ROADMAP.md
priority: low
type: feature
project: Publisher
ordinal: 63000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The chatbot is the second half of the question engine (with Chart a Day) and the clearest showcase of the semantic layer. It works locally but can't answer Intelligence frame questions until its catalogs are loaded. The ROADMAP names this as the first step when the chatbot resumes. Labeled paused.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 theme_catalog.yml, intelligence_catalog.yml and question_catalog.yml load in chatbot/query/catalogs.py
- [ ] #2 An Intelligence frame question runs through the query pipeline locally
- [ ] #3 The semantic layer alignment pass (pip-54) is done first or its open issues are listed
<!-- AC:END -->
