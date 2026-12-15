---
id: PIP-49
title: GDP and clustering refresh for the Intelligence marts
status: To Do
assignee: []
created_date: '2026-12-15T01:49:12Z'
labels:
  - foundations
dependencies: []
documentation:
  - foundations/ROADMAP.md
  - exploration/intelligence_framework/IRS_FIX_RERUN_REVIEW.md
priority: medium
type: task
project: Intelligence
ordinal: 53000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Gold carries BEA CAGDP2 county GDP through 2024, but the Intelligence marts still use the June (2023) values for productivity_growth_5yr, industry_concentration_hhi and pct_real_gdp_information. Taking the refresh moves about 16% of Opportunity and 10% of cross-frame memberships and revises trajectory history for two GDP metrics, so it needs its own review (Dan, 2026-10-26). The N11 IRS rebuild (pip-9) also reruns the frames; consider doing both in one rerun.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The three GDP inputs use the 2024 CAGDP2 values and the marts are rescored
- [ ] #2 A fixed, reviewed name map exists for the Opportunity and cross-frame namers, so unchanged clusters keep their names when inputs shift
- [ ] #3 Why some metros fall back to 2017 or 2020 GDP values is explained and handled
- [ ] #4 The effect on mart_explanation_q1.tract_2020_harmonized_counts (about 20,000 tracts) is handled in the same rebuild
- [ ] #5 Membership changes and trajectory revisions are summarized against the IRS review's control runs
- [ ] #6 Gate: Dan has reviewed and approved the refreshed memberships and names
<!-- AC:END -->
