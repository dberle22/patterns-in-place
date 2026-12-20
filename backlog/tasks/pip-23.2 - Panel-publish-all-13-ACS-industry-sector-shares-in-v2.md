---
id: PIP-23.2
title: 'Panel: publish all 13 ACS industry sector shares in v2'
status: To Do
assignee:
  - '@dan'
created_date: '2026-12-20T12:52:14Z'
labels:
  - panel
milestone: m-2
dependencies: []
parent_task_id: PIP-23
priority: high
type: feature
ordinal: 87000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
v2026.1 publishes 4 of the 13 ACS sector shares, though acs_industry_concentration_hhi is computed from all 13. Without the other 9, users can't see what drives concentration outside the extremes, e.g. public-administration or agriculture towns. gold.economics_industry_wide already holds all 13 (foundations/etl/gold/gold_economy_industry.sql), so this is a release-contract and documentation change, not a new source. It is the headline addition of v2 and the basis of the launch analysis (pip-16).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 config/tables.yml publishes the 9 missing pct_acs_ind_* shares as required fields
- [ ] #2 Each new field has its C24030 lineage in docs/economics_industry_wide.md and the audit references
- [ ] #3 For every CBSA-year, the 13 shares sum to 1 and their squares sum to acs_industry_concentration_hhi, within rounding
- [ ] #4 METHODOLOGY.md and the CHANGELOG describe the addition
<!-- AC:END -->
