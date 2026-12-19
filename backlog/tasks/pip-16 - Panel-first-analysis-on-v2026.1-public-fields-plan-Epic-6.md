---
id: PIP-16
title: 'Panel: first analysis on v2026.1 public fields (plan Epic 6)'
status: To Do
assignee: []
created_date: '2026-12-15T00:13:18Z'
updated_date: '2026-12-15T00:24:34Z'
labels:
  - panel
milestone: m-2
dependencies:
  - PIP-14
documentation:
  - public-cbsa-panel/BUILD_PLAN.md
  - public-cbsa-panel/public_cbsa_panel_spec.md
priority: medium
type: feature
project: Public Panel
ordinal: 20000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The launch needs one finding-led analysis that anyone can reproduce from the release. An ACS industry-concentration analysis is the first candidate because its coverage suits a broad CBSA comparison. Sparse BEA GDP-share fields and BEA GDP industry HHI can't be the headline until the v2 coverage investigation resolves their missingness.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A first analysis question is selected whose inputs have suitable v2026.1 coverage
- [ ] #2 The analysis uses only documented v2026.1 public fields
- [ ] #3 One publication-ready chart from economics_industry_wide carries the analysis on its own, with a reproducible query or script and a source note
- [ ] #4 The analysis query and caveats are documented so its claims can be reproduced from v2026.1
<!-- AC:END -->
