---
id: PIP-23
title: 'Panel: build and publish v2 (full industry breakdown)'
status: Done
assignee:
  - '@claude'
created_date: '2026-12-15T00:13:20Z'
updated_date: '2026-12-21T10:46:40Z'
labels:
  - panel
milestone: m-2
dependencies:
  - PIP-20
  - PIP-23.2
  - PIP-23.1
  - PIP-82
documentation:
  - public-cbsa-panel/BUILD_PLAN.md
priority: high
type: feature
project: Public Panel
ordinal: 27000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
v2 publishes all 13 ACS industry sector shares and fixes the Española, NM 2018 NaN defect, so the launch can run on the full industry breakdown. It ships soon, ahead of the ACS 2021–2025 refresh, which becomes v3. Decided 2026-12-20. Any v2 correction or refresh must leave the published v2026.1 record untouched and go through the same verification as the first release.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A new candidate directory is built and the manifest and coverage report are regenerated
- [x] #2 The public artifact verifier passes and the candidate is compared with v2026.1
- [x] #3 Dan has approved the changelog and coverage diff
- [x] #4 v2 is published as a new Zenodo version under the existing concept DOI, with no files in v2026.1 modified or replaced
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Download v2026.1 from Zenodo (record 23020706) outside the repo; verify it.
2. Build the candidate (status candidate_pending_review) into public-cbsa-panel/output/v2026.2-candidate against the v2026.1 manifest; run the public verifier.
3. Run compare_releases.py and show Dan the CHANGELOG entry and the comparison. Stop.
4. Dan approves (Backlog comment + commit setting approved_for_publication), reserves the v2026.2 DOI as a new version under concept DOI 10.5281/zenodo.23020705; CITATION.cff and the dated CHANGELOG heading are updated.
5. Rebuild into output/v2026.2, copy CITATION.cff, pass check_release.py with --reviewed-candidate, upload (Dan). Named v2027.1 instead if published after 2026.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-20 candidate built: public-cbsa-panel/output/v2026.2-candidate (gitignored), manifest.json + coverage_report.md regenerated; public verifier passes. Comparison against the v2026.1 Zenodo download: public-cbsa-panel/output/v2026.2-vs-v2026.1.md. Rows unchanged (1915 / 12085 / 12085); economics_industry_wide 14 → 23 columns (9 added shares, carried-over columns keep relative order, 9 shift position); only changed cells are the 9 Española 2018 cells (NaN, or 0 for acs_ind_total_emp, → NULL); every other carried-over cell identical. Candidate Parquet sha256: crosswalk/economics/affordability recorded in its manifest. Waiting on Dan's approval (AC #3). No v2026.1 file touched.
2026-12-21 approval: Dan has reviewed the Changelog and review outputs. Approved.

2026-12-21: DOI reserved by Dan as a new version under concept 10.5281/zenodo.23020705: 10.5281/zenodo.25484415 (Dan sent "25484415v"; trailing v treated as a typo, Dan to confirm against the draft). CITATION.cff and dated CHANGELOG heading committed. Approved build rebuilt from the original warehouse (lock released) into public-cbsa-panel/output/v2026.2 with CITATION.cff; public verifier passes; check_release.py passes against the v2026.1 download and the reviewed candidate (Parquet byte-identical). Waiting on Dan to upload and publish (AC #4).

2026-12-21: Dan published v2026.2 on Zenodo (record 25484415, version DOI 10.5281/zenodo.25484415, concept 10.5281/zenodo.23020705). Post-publication check passed: the 7 downloaded files are byte-identical (md5) to output/v2026.2; verifier passes on the download; Zenodo shows v2026.2, CC BY 4.0, Dataset; concept lists v2026.2 and v2026.1; v2026.1 record unchanged (same manifest md5, 7 files). Public repo: dberle22/metro_micro_panel PR #2 merged (3fde9d7) with changelog, citation, release record, methodology, table docs, README, RELEASE_BUILD and version-neutral example comments; GitHub release v2026.2 published on 3fde9d7, latest, 0 assets; no webhooks and no GitHub-archived Zenodo record. Monorepo: RELEASES.md, README, PUBLIC_REPOSITORY_README.md (synced to the public README), docs/STATUS.md updated.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: @dan
created: 2026-12-21T10:33:17Z

---

Approved by Dan on 2026-12-21 (in session): the v2026.2 changelog and the coverage diff public-cbsa-panel/output/v2026.2-vs-v2026.1.md for candidate public-cbsa-panel/output/v2026.2-candidate (manifest.json sha256 2956fd6f4da08f2ee44e58de6f884e0dc8e54c6a0ab9310873b01881079b86a4).

---
<!-- COMMENTS:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Published v2026.2 as a new Zenodo version (record 25484415, DOI 10.5281/zenodo.25484415) under concept DOI 10.5281/zenodo.23020705, through the pip-20 workflow: candidate built and compared with the v2026.1 download, Dan approved the changelog and diff, the approved rebuild passed check_release.py, and Dan uploaded it. The release adds the nine remaining ACS industry shares (13 total) and publishes Española, NM 2018 as documented NULLs; row counts and every other carried-over value are unchanged. The published files match the approved build byte for byte and pass the public verifier; v2026.1 is untouched. The companion GitHub release v2026.2 and the public docs are live on dberle22/metro_micro_panel. Follow-up already tracked: pip-16 (analysis on v2 fields) and pip-83 (v3 ACS refresh).
<!-- SECTION:FINAL_SUMMARY:END -->
