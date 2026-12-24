# Posting checklist: Metro & Micro Panel v2026.2 launch (pip-18)

Status: for Dan. These are Dan's steps; nothing here has been done yet. The copy is in
[LAUNCH_MATERIALS.md](LAUNCH_MATERIALS.md). Sequence and channel rules come from the
"Distribution and post strategy" section of `../public_cbsa_panel_spec.md`.

## Before anything goes out

- [ ] Rerun the quickstart on a clean machine with only the DuckDB CLI installed, from the
      `curl` line onward, and check the rows match the snippet in LAUNCH_MATERIALS.md.
- [ ] The public repo's `examples/` and README read downloaded files and list their dependencies
      (the fix is in the monorepo; it reaches dberle22/metro_micro_panel through its own PR).
- [ ] The launch points to Zenodo only. Source Cooperative (pip-15) doesn't gate it; a mirror, if
      it comes, gets its own post.
- [ ] Final edit of every draft; replace each `<ANALYSIS_URL>`.
- [ ] Confirm every link resolves: Zenodo record 25484415, DOI 10.5281/zenodo.25484415,
      github.com/dberle22/metro_micro_panel, the analysis URL.

## Week 1: the analysis

- [ ] Merge the monorepo PR first, so the article's GitHub link to the analysis folder on `main` works.
- [ ] Edit and publish the article draft (`analysis/2026-12_industry_concentration/article.md`) on
      Substack, with the chart image uploaded. Record the URL; it replaces each `<ANALYSIS_URL>`.
      (pip-18 AC 1)

## Week 2: Data Is Plural and NICAR-L, on different days

- [ ] Submit the Data Is Plural paragraph. (AC 2)
- [ ] Post the NICAR-L message as plain text, quickstart inline. (AC 3)
- [ ] Note documentation questions from NICAR replies for pip-22.

## Week 3: X, then Cloud-Native Geospatial Forum

- [ ] Post the five-part X thread with the chart and alt text on post 1. (AC 4)
- [ ] Write the crosswalk and Parquet architecture piece (not drafted yet; only the forum intro is),
      then post it to the Cloud-Native Geospatial Forum on a later day. (AC 4)
- [ ] Decide whether the Hacker News hook ("935 CBSAs, one DuckDB query, no signup") is strong
      enough; record the decision either way. (AC 5)

## Week 4 and later: LinkedIn

- [ ] Wait for a concrete usage or feedback story, fill the placeholder, and publish. (AC 6)

## Later: Bluesky

- [ ] Once Chart a Day posts are running on Bluesky, post the same finding-led thread there. (AC 7)

## Throughout

- [ ] No two channels on the same day.
- [ ] Don't offer a hosted or remote query endpoint.
- [ ] Log where each post went and its date in pip-18's notes; feedback goes to pip-22.
