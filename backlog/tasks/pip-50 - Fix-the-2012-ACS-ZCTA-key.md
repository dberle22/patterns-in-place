---
id: PIP-50
title: Fix the 2012 ACS ZCTA key
status: To Do
assignee: []
created_date: '2026-12-15T01:49:13Z'
labels:
  - foundations
dependencies: []
documentation:
  - foundations/ROADMAP.md
priority: medium
type: bug
project: Foundations
ordinal: 54000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
ACS 2012 ZCTA rows carry a 7-character geo_id (state code plus ZCTA, e.g. 3612202) while 2013 on is the plain 5-digit ZCTA. Joins on 5-digit ZCTAs drop 2012, and 2013's lagged values come out null (found 2026-10-23).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Every ACS *_zcta staging table and its Silver table is found
- [ ] #2 The shared Silver step (e.g. standardize_acs_df) keeps the last 5 characters for 2012 ZCTA keys, with no duplicates created in any table
- [ ] #3 Affected tables are rebuilt and 2012 rows join to 2013
<!-- AC:END -->
