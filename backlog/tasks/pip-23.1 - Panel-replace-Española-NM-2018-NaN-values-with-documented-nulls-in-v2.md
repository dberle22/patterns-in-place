---
id: PIP-23.1
title: 'Panel: replace Española, NM 2018 NaN values with documented nulls in v2'
status: To Do
assignee:
  - '@dan'
created_date: '2026-12-20T12:27:29Z'
updated_date: '2026-12-20T15:14:20Z'
labels:
  - panel
milestone: m-2
dependencies: []
parent_task_id: PIP-23
priority: high
type: bug
ordinal: 85000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The published v2026.1 release has one bad CBSA-year: Española, NM (CBSA 21580, Rio Arriba County 35039) in 2018. In economics_industry_wide, acs_ind_total_emp is 0, and the four ACS industry shares and acs_industry_concentration_hhi are NaN. In affordability_wide, median_hh_income, rent_to_income and value_to_income are NaN. The docs call these fields never null, and coverage_report.md counts the rows as present, so users hit NaN with no warning. The NaN is already in gold.economics_industry_wide and gold.affordability_wide, so it comes from upstream of the release builder. Getting real values means .Renviron and a large ETL re-run (pip-84), which is too big for v2. v2 therefore publishes honest, documented nulls and stops NaN from ever shipping again. Real values, if Census has them, come in v3 through the child task of pip-83. Decided 2026-12-20.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A Census API or data.census.gov lookup (no ETL) records whether 2018 ACS 5-year values exist for Rio Arriba County (C24030_001, B19013_001)
- [ ] #2 v2 publishes NULL, not NaN, for the affected Española 2018 fields, with the zero acs_ind_total_emp also set to NULL; the release contract allows these as the one documented exception
- [ ] #3 The table docs, METHODOLOGY known limitations and coverage report state the exception and why
- [ ] #4 The release build fails on any NaN or infinite value in a numeric field
- [ ] #5 A known-issue note for v2026.1 is in RELEASES.md and the public README
<!-- AC:END -->
