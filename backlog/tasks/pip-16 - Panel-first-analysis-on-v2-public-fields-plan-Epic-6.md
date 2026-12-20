---
id: PIP-16
title: 'Panel: first analysis on v2 public fields (plan Epic 6)'
status: To Do
assignee: []
created_date: '2026-12-15T00:13:18Z'
updated_date: '2026-12-20T12:52:21Z'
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
- [ ] #1 A first analysis question is selected whose inputs have suitable v2 coverage
- [ ] #2 The analysis uses only documented v2 public fields
- [ ] #3 One publication-ready chart from economics_industry_wide carries the analysis on its own, with a reproducible query or script and a source note
- [ ] #4 The analysis query and caveats are documented so its claims can be reproduced from v2
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Run the analysis on the Zenodo v2026.1 files (downloaded and verified with verify_release.py), not the private warehouse.
2. Question: which CBSAs have the least diverse employment, and what are they concentrated in (ACS HHI, 2024 panel year, all 935 CBSAs).
3. Chart: top 20 by HHI, colored by largest sector, pip_theme colors. Check that the largest published share is the largest of all 13.
4. Write the query, chart script, output CSV and README with caveats in public-cbsa-panel/analysis/2026-12_industry_concentration/.
5. Dan approves the question and headline (AC 1) before closing.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-20: Draft done in public-cbsa-panel/analysis/2026-12_industry_concentration/. 13 of the top 20 (36 of the top 50) lead with education and health care, 6 with manufacturing, and Los Alamos with professional services. The largest-sector claim was checked against all 13 sectors (minimum margin 0.177).
Data defect found: Española, NM (21580) in 2018 has acs_ind_total_emp = 0 and NaN in the four ACS shares, the HHI, median_hh_income, rent_to_income and value_to_income. The fields are documented as never null, and coverage_report counts these as present. Not fixed here; needs a decision on a follow-up task.
The project venvs and the Foundations DuckDB are missing on this machine, so the work used a scratch venv.

2026-12-20: Back to To Do. The analysis moves to v2 (13 sectors) and is blocked on pip-23; the v2026.1 draft stays in the analysis folder as the template.
<!-- SECTION:NOTES:END -->
