---
id: PIP-52
title: Fix the missing Suffolk and Ulster ACS tracts for 2023 and 2024
status: To Do
assignee: []
created_date: '2026-12-15T01:49:13Z'
labels:
  - foundations
  - mdd-program
dependencies: []
documentation:
  - foundations/ROADMAP.md
priority: medium
type: bug
project: Foundations
ordinal: 56000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
14 Suffolk County, NY tracts (36103) are missing from staging.acs_age_tract for 2023 and 2024, so Suffolk tracts in gold.population_demographics sum to 1,452,567 against the county's 1,530,146 (77,579 short). They are present through 2022 and county rows are complete. One Ulster County tract (36111) also drops between 2022 and 2023. The NY series Population Map greys these tracts out as no data until this is fixed (found 2026-10-18).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The 2023 and 2024 ACS tract files are re-pulled for the affected counties and the cause of the loss is found
- [ ] #2 Other ACS tract tables are checked for the same gap
- [ ] #3 Suffolk tract population sums to the county total for 2023 and 2024 after the rebuild
- [ ] #4 The ROADMAP row is removed
<!-- AC:END -->
