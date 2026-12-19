---
id: PIP-4.4
title: >-
  Growth ranking: ACS 1 year population and nativity, plus B01003 MOEs (plan
  Epic 4d)
status: To Do
assignee: []
created_date: '2026-12-15T00:13:15Z'
updated_date: '2026-12-15T00:24:34Z'
labels:
  - mdd-program
  - foundations
milestone: m-0
dependencies:
  - PIP-4.2
documentation:
  - >-
    metro-deep-dive-program/issues/ny_state/rankings_and_analyses/growth/GROWTH_VISUALS_BUILD_PLAN.md
parent_task_id: PIP-4
priority: medium
type: feature
project: NY Series
ordinal: 8000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Annual nativity and the newest year come only from ACS 1 year; MOEs are needed to test whether small micro changes are real, but acs_drop_moe.R strips them at ingest. Open decision 10 says do this after PEP lands, and drop it if views 1f and 4c work from PEP alone.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 acs_ingest.R with survey acs1 loads B01003 and B05002 for CBSA and county, 2010 to 2025, skipping 2020
- [ ] #2 B01003 MOEs for CBSAs and counties at 2014 and 2024 (5 year) are kept in a small separate table
- [ ] #3 Checks pass: CBSA and county counts per year (65,000 threshold) and 1 year vs 5 year on the overlap
- [ ] #4 Gate: Dan has reviewed
<!-- AC:END -->
