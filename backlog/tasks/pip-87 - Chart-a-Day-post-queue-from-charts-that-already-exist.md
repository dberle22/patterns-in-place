---
id: PIP-87
title: 'Chart a Day: post queue from charts that already exist'
status: In Progress
assignee: []
created_date: '2026-12-28T10:46:15Z'
updated_date: '2026-12-29T02:11:31Z'
labels:
  - publisher
milestone: m-14
dependencies: []
references:
  - metro-deep-dive-program/issues/ny_state/primer/series_intro/output/drafts
  - >-
    metro-deep-dive-program/issues/ny_state/metro_deep_dives/albany/part_1/output/drafts
  - >-
    public-cbsa-panel/analysis/2026-12_industry_concentration/industry_concentration_top20_2024.png
  - publisher/chart_a_day/output
priority: high
type: task
project: Chart a Day
ordinal: 93000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Posting can start before the runner or new questions exist, because finished charts are already in the repo: 6 from the published Series Intro, 13 from Albany Part 1, the panel analysis chart, and 28 July manual runs (q001 to q028). The July runs use ACS 2019-2023, a year behind the 2020-2024 data the NY pieces and panel use, and the roughly 10 charts already on X were never recorded, so some of the queue may already be spent.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Dan and Claude have reviewed the roughly 10 charts already on X, and each is marked keep, refresh or remove with a one-line reason (decided 2026-12-28 in pip-86: keep them only if they hold up, otherwise start over); kept ones are marked as posted
- [ ] #2 Every candidate chart is triaged as post as is, needs a fix (with the fix named) or drop, with a one-line reason
- [ ] #3 July runs on ACS 2019-2023 are marked to post with their vintage, rerun on 2020-2024, or drop
- [ ] #4 A queue of at least 12 posts (4 weeks at 3 a week) is written down in order, each with its chart file, its copy and the link it points to
- [ ] #5 Copy for each queued post is within the X character limit and cites source and vintage
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-28 review of the live X posts (from Dan's screenshots; X blocks automated reads). 12 posts, 2026-07-14 to 2026-08-18, 4-8 views each, all from the July manual runs (ACS 2019-2023).

Shared flaws: footers show internal table names (gold.housing_core_wide + gold.dim_geo) instead of a public source, and "Vintage" is the run date, not the data year; no Substack link or Patterns in Place mention; one ACS vintage behind.

Verdicts:
- Jul 14, DC highest median household income (top 10 states): KEEP as history, not counted
- Jul 15, Miami tops cost-burdened renters (top 20 CBSAs, 250k+): REFRESH, strongest post. Redo on 2020-2024; note that college towns (Gainesville, College Station) rank high partly from student renters
- Jul 28, Denver median gross rent vs Austin, Nashville, Charlotte: REFRESH (the only post with a reply)
- Aug 8, top 15 CBSAs by 5-year population growth: REFRESH, sourced from the Growth piece's PEP data rather than ACS
- REMOVE (Dan deleted them 2026-12-28): Jul 19 Sun Belt income 2015-2023 (overlapping 5-year ACS read as an annual series, nominal dollars); Jul 28 top 5 growth indexed (same problem); Aug 1 rent-to-income box plot (claims change from a snapshot); Aug 1 median age box plot (no finding); Aug 4 Miami single bar (duplicate of Jul 15); Aug 6 Phoenix rent vs West (claim not shown); Aug 18 growth vs rent-to-income scatter ("Unknown" region in legend); undated Honolulu diversity ranking (copy says not coastal, list is mostly coastal)

The three REFRESH charts are queue candidates. If their originals are still live, delete each when its refreshed version posts.
<!-- SECTION:NOTES:END -->
