---
id: PIP-84
title: >-
  Foundations: bring .Renviron and the raw-data folders over from the old
  machine
status: To Do
assignee:
  - '@dan'
created_date: '2026-12-20T13:09:17Z'
labels:
  - foundations
dependencies: []
priority: medium
type: chore
ordinal: 89000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The R ETL reads .Renviron (template: foundations/etl/.Renviron.example) for DB_PATH, OLD_DB_PATH and the raw-data paths DATA, DATA_RAW and DATA_DEMO_RAW, plus the BEA_KEY, CENSUS_API_KEY and BLS_KEY API keys for new source pulls. None of these is on the new machine. The panel v2 build does not need them, but the v3 ACS refresh (pip-83) does, and so does any re-run of the R pipeline, possibly including the pip-23.1 fix. The raw-data folders matter most: they live outside the repo, and without them re-running staging means downloading every source again. Copy them before the old machine is retired. The API keys can be requested again if lost.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 .Renviron exists at the repo root with the variables in foundations/etl/.Renviron.example set for this machine
- [ ] #2 The folders DATA, DATA_RAW and DATA_DEMO_RAW point to exist on this machine
- [ ] #3 An R ETL script that reads DB_PATH runs against the restored warehouse
<!-- AC:END -->
