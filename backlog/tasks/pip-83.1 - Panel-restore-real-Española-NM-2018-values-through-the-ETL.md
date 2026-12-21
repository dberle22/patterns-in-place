---
id: PIP-83.1
title: 'Panel: restore real Española, NM 2018 values through the ETL'
status: Done
assignee:
  - '@dan'
created_date: '2026-12-20T15:14:20Z'
updated_date: '2026-12-21T00:43:14Z'
labels:
  - panel
  - foundations
milestone: m-3
dependencies:
  - PIP-84
  - PIP-23.1
parent_task_id: PIP-83
priority: low
type: bug
ordinal: 90000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
v2 publishes documented nulls for Española, NM (CBSA 21580, Rio Arriba County 35039) in 2018 because the values are NaN in Gold (see pip-23.1). If pip-23.1 found that Census did publish 2018 ACS 5-year values for the county, the gap is in our pipeline. Fixing it means tracing the county through staging, silver and gold and re-running the ETL, which needs .Renviron and the raw-data folders (pip-84). It belongs in v3, because the ETL runs for the ACS 2021–2025 refresh anyway. If Census has no values, record that and close this task.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The point where Rio Arriba County 2018 becomes missing or zero is found in staging, silver or gold, or Census is confirmed to have no values
- [ ] #2 If the values exist, the ETL is fixed and Gold holds real 2018 values for the county
- [ ] #3 v3 publishes the real values and the changelog notes the correction from v2's nulls
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-20 (from pip-23.1): Census did not publish 2018 ACS 5-year C24030 or B19013 for Rio Arriba County: ACS errata note 125 (data collection error) suppressed income/earnings and labor force/employment for 2014-2018, confirmed by data.census.gov (HTTP 204 for 2018, values for 2017 and 2019). Per this task, record and close; no ETL trace needed. Dan to confirm.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Census has no 2018 ACS 5-year values for Rio Arriba County: ACS errata note 125 (data collection error) suppressed the county's 2014-2018 income, earnings, labor force and employment estimates. Confirmed via data.census.gov on 2026-12-20 (C24030 and B19013 return no 2018 data; 2017 and 2019 do). The NaN is not a pipeline loss, so there is nothing for the ETL to fix. AC #2 and #3 apply only if the values existed and are left unchecked as not applicable. v2026.2 and later publish documented NULLs for Española 2018. Closed by Dan, 2026-12-20.
<!-- SECTION:FINAL_SUMMARY:END -->
