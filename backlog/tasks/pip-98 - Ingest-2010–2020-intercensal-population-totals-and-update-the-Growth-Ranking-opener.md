---
id: PIP-98
title: >-
  Ingest 2010–2020 intercensal population totals and update the Growth Ranking
  opener
status: Done
assignee:
  - '@codex'
created_date: '2026-12-29T02:21:46Z'
updated_date: '2026-12-29T02:30:27Z'
labels:
  - foundations
  - mdd-program
milestone: m-0
dependencies:
  - PIP-6
references:
  - >-
    https://www.census.gov/data/tables/time-series/demo/popest/intercensal-2010-2020-national.html
  - https://www.census.gov/programs-surveys/popest/guidance.html
documentation:
  - >-
    metro-deep-dive-program/issues/ny_state/rankings_and_analyses/growth/GROWTH_VISUALS_BUILD_PLAN.md
  - foundations/etl/PEP_COMPONENTS_SPEC.md
priority: high
type: feature
project: Foundations
ordinal: 104000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Census’s 2010–2020 intercensal national and state workbook (NST-EST2020INT-POP) provides its preferred estimates for total population between the 2010 and 2020 counts. Ingest the national and state workbook as a reusable Foundations source, then use its historical U.S. and New York totals in a revised opener before PIP-7 final exports. County intercensal files are outside scope. The ACS ranking and PEP component accounting use their existing sources and windows.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Foundations has a reproducible ingest of the official NST-EST2020INT-POP workbook with source provenance and uniquely keyed totals. Observation dates preserve the April 1, 2010 and April 1, 2020 benchmarks and July 1 estimates for 2010–2019.
- [x] #2 Coverage, keys, dates and published U.S. and New York totals are verified against the workbook. The intercensal totals remain distinct from postcensal series and PEP components.
- [x] #3 A revised NY–U.S. opener uses intercensal totals through April 2020 and the existing V2025 population series from July 2020 through July 2025, with the series transition labeled. It reports the difference in endpoint percentages compared with the approved draft.
- [x] #4 The locked NY Series notebooks pass strict marimo checks and full headless runs. The revised draft PNG is inspected and brought to Dan for review before PIP-7 final exports.
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Download and stage the official workbook. Inspect the published geography rows, date columns and NY/U.S. values in staging.
2. Build a separately keyed Silver table. Verify workbook parity, then wire both steps into Foundations and document the source.
3. Render a second opener using the dated April-to-July 2020 source transition and the July 2012 intercensal baselines. Verify endpoints, run both locked notebooks, inspect the PNG and bring it to Dan for review.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Loaded staging and Silver into the canonical DuckDB sequentially. Independently read the workbook cells and verified all 684 values, the 57 geography labels and 12 dates. The Silver geography/date primary key is enforced. The official download path and a repeat Silver refresh also passed on an isolated database.

Both locked Growth Ranking notebooks passed marimo check --strict and full headless HTML runs. Inspected output/drafts/opener-ny-us-trend-intercensal.png and verified the previously approved PNGs by checksum. July 2025 growth is NY +1.23% (−0.96 pp) and U.S. +8.73% (−0.16 pp). The comparison is in the Growth Ranking build plan. Dan’s review is pending before PIP-7 final exports.

Dan approved the intercensal opener on 2026-12-28 for the PIP-7 final exports.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Loaded and verified all 684 official intercensal population values in Foundations staging and Silver across 57 geographies and 12 dates. Both locked Growth Ranking notebooks passed strict marimo checks and headless runs. Dan approved the intercensal opener for PIP-7. The July 2025 growth rates are +1.23% for New York and +8.73% for the U.S.
<!-- SECTION:FINAL_SUMMARY:END -->
