---
id: PIP-23.1
title: 'Panel: fix Española, NM 2018 NaN values for v2'
status: To Do
assignee:
  - '@dan'
created_date: '2026-12-20T12:27:29Z'
updated_date: '2026-12-20T12:52:15Z'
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
The published v2026.1 release has one bad CBSA-year: Española, NM (CBSA 21580, Rio Arriba County 35039) in 2018. In economics_industry_wide, acs_ind_total_emp is 0, and the four ACS industry shares and acs_industry_concentration_hhi are NaN. In affordability_wide, median_hh_income, rent_to_income and value_to_income are NaN. The docs call these fields never null, and coverage_report.md counts the rows as present, so users hit NaN with no warning. Found 2026-12-20 during pip-16. The cause is unknown. Check first whether the Census Bureau itself published no 2018 ACS 5-year values for Rio Arriba County (a known source gap) before investigating the Foundations ACS load. v2026.1 is immutable, so the fix ships in v2.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Census data for 2018 ACS 5-year Rio Arriba County (C24030_001 and B19013_001) is checked on data.census.gov or the Census API, and the cause is recorded: a source gap or our pipeline
- [ ] #2 v2 has real values for this CBSA-year, or documented nulls instead of NaN if the source has none
- [ ] #3 The release verifier or coverage report fails on any NaN or infinite value in a numeric field
- [ ] #4 A known-issue note for v2026.1 is in RELEASES.md and the public README until v2 ships
<!-- AC:END -->
