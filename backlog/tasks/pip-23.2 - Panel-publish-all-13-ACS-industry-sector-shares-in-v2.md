---
id: PIP-23.2
title: 'Panel: publish all 13 ACS industry sector shares in v2'
status: Done
assignee:
  - '@dan'
created_date: '2026-12-20T12:52:14Z'
updated_date: '2026-12-21T00:38:40Z'
labels:
  - panel
milestone: m-2
dependencies: []
parent_task_id: PIP-23
priority: high
type: feature
ordinal: 87000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
v2026.1 publishes 4 of the 13 ACS sector shares, though acs_industry_concentration_hhi is computed from all 13. Without the other 9, users can't see what drives concentration outside the extremes, e.g. public-administration or agriculture towns. gold.economics_industry_wide already holds all 13 (foundations/etl/gold/gold_economy_industry.sql), so this is a release-contract and documentation change, not a new source. It is the headline addition of v2 and the basis of the launch analysis (pip-16).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 config/tables.yml publishes the 9 missing pct_acs_ind_* shares as required fields
- [x] #2 Each new field has its C24030 lineage in docs/economics_industry_wide.md and the audit references
- [x] #3 For every CBSA-year, the 13 shares sum to 1 and their squares sum to acs_industry_concentration_hhi, within rounding
- [x] #4 METHODOLOGY.md and the CHANGELOG describe the addition
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. config/tables.yml: version v2026.2 (Dan, 2026-12-20); add the 9 missing pct_acs_ind_* shares as required DOUBLE fields, all 13 in the canonical C24030 sector order between acs_ind_total_emp and acs_industry_concentration_hhi (the 4 existing shares keep their relative order).
2. Lineage: 9 rows in audit/public_column_lineage.csv; C24030 male+female line pairs (foundations/etl/staging/get_acs_labor.R) in docs/economics_industry_wide.md and audit/source_references.md.
3. Release-build check: for every CBSA-year with non-null shares, |sum of 13 - 1| and |sum of squares - HHI| within tolerance; fail the build otherwise. Unit-test it.
4. METHODOLOGY.md and CHANGELOG (v2026.2 entry).
5. Build a scratch v2026.2 candidate with --prior-manifest v2026.1 --allow-coverage-change; verifier; cell comparison with v2026.1 (only the 9 added columns may differ).
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-20 (Claude): contract is v2026.2 (Dan chose it 2026-12-20) with status candidate_pending_review until Dan approves. All 13 shares are required DOUBLE fields in C24030 order. Lineage: 9 rows in audit/public_column_lineage.csv; male/female C24030 line pairs (from foundations/etl/staging/get_acs_labor.R) in docs/economics_industry_wide.md and a new sector table in audit/source_references.md. New contract block share_families + build_release.share_family_errors: every row must have all 13 shares and the HHI, or none, with sum = 1 and sum of squares = HHI within 1e-9; 4 new unit tests (8 pass).
Gold check: across 12,085 CBSA rows, max |sum-1| = 3.3e-16 and max |sum sq - HHI| = 5.6e-17; the one failure is Española 2018 (all NaN). The new check makes the v2026.2 build fail on that row, so the full candidate waits on pip-23.1.

2026-12-20: AC3 verified on the v2026.2 candidate Parquet: 12,084 CBSA-years with shares (the 12,085th is the documented Española 2018 NULL row); max |sum-1| = 3.3e-16, max |sum of squares - HHI| = 5.6e-17; HHI range 0.097-0.365. The build enforces it at 1e-9.

2026-12-20: Dan reviewed the v2026.2 candidate (coverage report, manifest, data, share-sum check) and approved.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
v2026.2 publishes all 13 ACS C24030 sector shares, with C24030 line lineage in the table docs, audit references and lineage ledger, plus methodology and changelog. A contract-declared share-family check fails the build unless every row's shares sum to 1 and their squares sum to the HHI; verified on the candidate to 3e-16. Contract version v2026.2 (Dan's choice), status candidate_pending_review until approval. Left In Progress until Dan reviews the PR.
<!-- SECTION:FINAL_SUMMARY:END -->
