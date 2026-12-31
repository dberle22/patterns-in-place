---
id: PIP-16
title: 'Panel: first analysis on v2 public fields (plan Epic 6)'
status: Done
assignee:
  - '@claude'
created_date: '2026-12-15T00:13:18Z'
updated_date: '2026-12-22T11:48:10Z'
labels:
  - panel
milestone: m-2
dependencies:
  - PIP-23
documentation:
  - public-cbsa-panel/BUILD_PLAN.md
  - public-cbsa-panel/public_cbsa_panel_spec.md
priority: medium
type: feature
project: Public Panel
ordinal: 20000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The launch needs one finding-led analysis that anyone can reproduce from the release. It runs on v2's full 13-sector ACS breakdown. A first draft on v2026.1 (top 20 by HHI) is in public-cbsa-panel/analysis/2026-12_industry_concentration/ and serves as the template. Sparse BEA GDP-share fields and BEA GDP industry HHI can't be the headline until pip-21 resolves their missingness.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A first analysis question is selected whose inputs have suitable v2 coverage
- [x] #2 The analysis uses only documented v2 public fields
- [x] #3 One publication-ready chart from economics_industry_wide carries the analysis on its own, with a reproducible query or script and a source note
- [x] #4 The analysis query and caveats are documented so its claims can be reproduced from v2
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Download the seven v2026.2 files from Zenodo record 25484415, check md5 against the record and run the public verify_release.py on them (not a local build).
2. Same question and metric as the v2026.1 draft (ACS HHI, panel year 2024, all 935 CBSAs); name the largest of all 13 sectors per area, and the runner-up.
3. Check the headline against base rates: how often each sector is largest across all areas, the top 50 and the top 20.
4. Update query.sql, add largest_sector_counts.sql, update make_chart.py (13-sector colors, v2026.2 source note), README findings and caveats. BEA GDP fields stay out (pip-21).
5. Dan reviews chart, headline and caveats (AC 1) before closing.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-20: Draft done in public-cbsa-panel/analysis/2026-12_industry_concentration/. 13 of the top 20 (36 of the top 50) lead with education and health care, 6 with manufacturing, and Los Alamos with professional services. The largest-sector claim was checked against all 13 sectors (minimum margin 0.177).
Data defect found: Española, NM (21580) in 2018 has acs_ind_total_emp = 0 and NaN in the four ACS shares, the HHI, median_hh_income, rent_to_income and value_to_income. The fields are documented as never null, and coverage_report counts these as present. Not fixed here; needs a decision on a follow-up task.
The project venvs and the Foundations DuckDB are missing on this machine, so the work used a scratch venv.

2026-12-20: Back to To Do. The analysis moves to v2 (13 sectors) and is blocked on pip-23; the v2026.1 draft stays in the analysis folder as the template.

2026-12-22: Reran on the published v2026.2 download (md5 match for all 7 files; verify_release.py passes). Top 20 and HHI values unchanged; the old 4-share largest-sector labels match the 13-share ones for all 20 (13 educ/health, 6 manufacturing, Los Alamos professional; min lead over 2nd sector 14 pp, St. Marys, PA). New context: educ/health is the largest sector in 813 of 935 areas (87%), so "leads with educ/health" is not distinctive; the 13 educ/health-led top-20 areas are exactly the 13 highest educ/health shares nationally (37-47% vs median 24%). Manufacturing is largest in 96 areas (10%) but 6 of the top 20 and 13 of the top 50. Headline kept, evidence reframed around share size. Queries tested on DuckDB 1.5.6 (Python) and 2.0.1 (CLI). Chart rendered in a throwaway uv env (pandas, matplotlib); panel env not changed. top20_2024.csv is gitignored by the repo-wide *.csv rule. Waiting on Dan review.

2026-12-22: Dan approved the headline in session. His reading: manufacturing hubs are over-represented in the top 20 (30% vs 10% base rate); educ/health-led areas are in by extreme share, not by leading. Possible deeper analysis noted by Dan, not yet a task. README reworded: top20_2024.csv is a regenerated output, not committed (repo-wide *.csv ignore).
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Reran the first analysis (ACS industry concentration, 2024, all 935 CBSAs) on the published v2026.2 Zenodo files, verified by md5 and verify_release.py. With all 13 sector shares, the largest sector is now named from the full set: 13 of the top 20 lead with education and health care, 6 with manufacturing, Los Alamos with professional services, each by at least 14 points. Headline kept (college and hospital towns), but the evidence now accounts for base rates: education and health care leads in 87% of all areas, and the 13 in the top 20 are the 13 highest shares nationally (37-47% vs median 24%); manufacturing leads in 10% of areas but 30% of the top 20. Updated query.sql, added largest_sector_counts.sql, updated make_chart.py (13-sector colors, v2026.2 source note), chart and README caveats. BEA GDP fields excluded pending pip-21. Queries tested on DuckDB 1.x and 2.x; the chart script needs pandas and matplotlib, outside the panel env.
<!-- SECTION:FINAL_SUMMARY:END -->
