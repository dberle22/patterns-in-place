---
id: PIP-23.1
title: 'Panel: replace Española, NM 2018 NaN values with documented nulls in v2'
status: Done
assignee:
  - '@dan'
created_date: '2026-12-20T12:27:29Z'
updated_date: '2026-12-21T00:38:40Z'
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
- [x] #1 A Census API or data.census.gov lookup (no ETL) records whether 2018 ACS 5-year values exist for Rio Arriba County (C24030_001, B19013_001)
- [x] #2 v2 publishes NULL, not NaN, for the affected Española 2018 fields, with the zero acs_ind_total_emp also set to NULL; the release contract allows these as the one documented exception
- [x] #3 The table docs, METHODOLOGY known limitations and coverage report state the exception and why
- [x] #4 The release build fails on any NaN or infinite value in a numeric field
- [x] #5 A known-issue note for v2026.1 is in RELEASES.md and the public README
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Census API lookup (no ETL, no key): 2018 ACS 5-year C24030_001E and B19013_001E for Rio Arriba County (state 35, county 039), plus 2017/2019 and the CBSA 21580 row for context. Record the result here and in pip-83.1.
2. Builder: after extraction, convert NaN to NULL only for the contract-declared exception (economics_industry_wide and affordability_wide, geo_id 21580, year 2018, named fields; the zero acs_ind_total_emp also becomes NULL). Any other NaN or infinity in a numeric field fails the build; the exception must match exactly the rows and fields it names (an exception that no longer applies also fails).
3. Null-rate checks exclude the documented exception cells, so the fields stay required with max_null_rate 0 for every other row.
4. Docs: table docs null behavior, METHODOLOGY known limitations, coverage report section listing the exception, CHANGELOG, RELEASES.md and PUBLIC_REPOSITORY_README known-issue note for v2026.1.
5. Unit tests; build the v2026.2 candidate; verifier; cell comparison with v2026.1 (differences only in the 9 new columns and the exception cells, NaN -> NULL).
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-20 (Claude): AC1 lookup. The Census API now refuses keyless requests (missing_key); the key would be CENSUS_API_KEY in .Renviron, so per Dan the lookup used keyless data.census.gov (api/access/data/table). Rio Arriba County (0500000US35039), ACS 5-year 2018: C24030, C24010, B19013 and B19001 return no data (HTTP 204), while B01003 (pop 39,307) and B25064 (median gross rent 621, matching Gold) are published. 2017 and 2019 C24030/B19013 return values (B19013: 33,422 and 39,952). Control: Santa Fe County 2018 B19013 = 59,192. Cause: ACS errata note 125, "Data Collection Error in Rio Arriba County, NM" (posted 2020-01-30), which suppressed the 2014-2018 5-year estimates for income and earnings, labor force and employment, migration and poverty. So Census has no 2018 values; the NaN is not a pipeline loss. CBSA 21580 has only this county.
AC2: the contract has a null_exceptions entry per table (15 cells in economics_industry_wide, 3 in affordability_wide). The builder nulls exactly those cells and fails if the key matches 0 or 2+ rows or a named cell holds a real value. Null-rate checks exclude exception cells, so the fields stay required. The manifest records the exceptions.
AC4: a NaN or infinite value in any DOUBLE field fails validation. Proved end to end against the warehouse: without the exception the build fails on all 17 NaN fields, and a stale exception (median_gross_rent added) fails naming the real 621. 13 unit tests pass.
AC3/AC5: table docs (Never null -> Null only for Española 2018, plus an exception section), METHODOLOGY coverage + known limitations, generated coverage_report.md section, CHANGELOG Fixed, RELEASES.md and PUBLIC_REPOSITORY_README known-issue notes for v2026.1.
Candidate v2026.2 (scratch): verifier passes; vs v2026.1 the only differences are the 9 added share columns and 9 Española 2018 cells NaN/0 -> NULL; 0 NaN/inf cells.

2026-12-20: Dan reviewed the v2026.2 candidate (coverage report, manifest, data, share-sum check) and approved.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
v2026.2 publishes documented NULLs for Española, NM 2018 instead of NaN, and the build now fails on any NaN or infinity. A keyless data.census.gov lookup plus ACS errata note 125 show Census suppressed Rio Arriba County's 2014-2018 income and employment estimates, so no real values exist; pip-83.1 should record that and close rather than re-run the ETL. The exception lives in the contract, is self-checking (fails once real values appear) and is documented in the table docs, Methodology, coverage report, changelog, RELEASES.md and the public README. Left In Progress until Dan reviews the PR.
<!-- SECTION:FINAL_SUMMARY:END -->
