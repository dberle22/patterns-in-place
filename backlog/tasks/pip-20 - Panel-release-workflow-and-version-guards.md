---
id: PIP-20
title: 'Panel: release workflow and version guards'
status: Review
assignee:
  - '@claude'
created_date: '2026-12-15T00:13:19Z'
updated_date: '2026-12-21T01:00:47Z'
labels:
  - panel
milestone: m-2
dependencies: []
documentation:
  - public-cbsa-panel/BUILD_PLAN.md
priority: high
type: feature
project: Public Panel
ordinal: 24000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Every immutable version needs automated guards and a documented human approval before upload, so a v2 can't ship with a mismatched version or an unreviewed coverage change.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A release workflow checks tag, path and manifest version agreement before an upload
- [x] #2 Release-to-release schema and coverage comparisons run against the prior manifest
- [x] #3 The human review and approval step for every immutable version is documented
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
Context: Zenodo upload is manual (Dan) and the Zenodo GitHub integration is off, so the release workflow is a local pre-upload guard in this workspace, not CI. The builder already enforces --version == config and a coarse row/schema prior-manifest gate.

1. scripts/compare_releases.py: compare a candidate release directory with the prior one. Manifest level: tables, column adds/removes/reorders, type changes, row counts, documented null exceptions, source vintages. Data level (Parquet): per-column non-null counts overall and by year, plus a key-matched check that values in carried-over columns are unchanged. Writes a Markdown diff for review.
2. scripts/check_release.py: pre-upload guard. Fails unless the version (vYYYY.N, year = current UTC year), tag, upload directory name, manifest version, bundled _manifest version, config version, CITATION.cff version and a CHANGELOG heading all agree; the version is newer than the prior manifest and its DOI differs from the prior version; contract_status is approved_for_publication; the upload set is exactly the seven expected files; hashes match the manifest; and, given the reviewed candidate, Parquet hashes and row counts are identical to what Dan approved.
3. Unit tests for both, alongside the existing fixtures.
4. Document the release workflow and the human approval step (RELEASES.md / BUILD.md), including that published versions are never modified.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Implemented as planned. Verified on real data 2026-12-20: v2026.1 downloaded from Zenodo record 23020706 (all 7 md5s match Zenodo, public verifier passes); v2026.2 candidate built from an APFS clone of the warehouse (the original was locked by the VS Code extension host; unchanged since 2026-11-02, no WAL); compare_releases.py on the pair reproduces the CHANGELOG exactly (9 added columns, 0 row changes, 9 changed cells all in the Española 2018 exception row, 0 elsewhere); a second build has byte-identical Parquet (bundled DuckDB is not byte-reproducible, so the guard checks it against its manifest hash and _manifest); check_release.py on the candidate fails for exactly the outstanding steps: approval status, CITATION.cff, dated CHANGELOG heading, final directory name. 25 unit tests pass (15 existing + 10 new).
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added the release workflow for every immutable version. scripts/compare_releases.py turns the builder's coarse prior-manifest gate into a reviewable diff: schema (adds, removes, moves, types, vintages, null exceptions), per-column coverage overall and by year, and key-matched value changes in carried-over columns, split by documented exception rows. scripts/check_release.py is the pre-upload guard: version, tag, directory, manifest, bundled _manifest, contract, CITATION.cff and dated CHANGELOG must agree; vYYYY.N naming against the prior version and the current UTC year; citation must not name the prior record; approved_for_publication in manifest and contract; exact 7-file upload set with matching hashes; Parquet identical to the reviewed candidate. BUILD.md documents the nine-step workflow and the human approval step (Backlog comment + status commit). tests/test_release_workflow.py covers both scripts. Local guard rather than CI because Zenodo upload is manual and the GitHub integration is off.
<!-- SECTION:FINAL_SUMMARY:END -->
