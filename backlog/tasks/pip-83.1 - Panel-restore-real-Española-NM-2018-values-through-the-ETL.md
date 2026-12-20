---
id: PIP-83.1
title: 'Panel: restore real Española, NM 2018 values through the ETL'
status: To Do
assignee:
  - '@dan'
created_date: '2026-12-20T15:14:20Z'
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
- [ ] #1 The point where Rio Arriba County 2018 becomes missing or zero is found in staging, silver or gold, or Census is confirmed to have no values
- [ ] #2 If the values exist, the ETL is fixed and Gold holds real 2018 values for the county
- [ ] #3 v3 publishes the real values and the changelog notes the correction from v2's nulls
<!-- AC:END -->
