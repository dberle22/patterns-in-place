# Work Log

**Status:** Active
**Updated:** 2026-12-31

A dated running log of what changed, newest date first: the place to look when picking work back up. Open work is on the Backlog.md board; the summary of finished work by initiative is [WORK_HISTORY.md](WORK_HISTORY.md).

## How entries get here

- **Task finished (automatic).** When a task moves to Done, from the CLI, the board or the web UI, Backlog.md runs [scripts/worklog_hook.py](../scripts/worklog_hook.py), which adds a line under today's date with the task's title, initiative and final summary. Write a good final summary and the entry writes itself.
- **Session (by hand).** At the end of a working session, add a session line under the date: what changed, with task IDs. Add **Come back to** lines for anything left open that isn't a task yet: a question, a follow-up session, a loose end.

```markdown
## YYYY-MM-DD

- **Session:** What changed, in a sentence or two (pip-N, pip-M).
  - **Come back to:** Something left open, and why it matters.
- **PIP-N Done:** Title (Initiative). Final summary.   ← added by the hook
```

When a "come back to" item becomes a task, add its ID to the line rather than deleting it.

---

<!-- Entries below, newest date first. The Backlog.md hook adds task lines here. -->

## 2026-12-29

- **PIP-41 Done:** Chart a Day: posting accounts and schedule (Chart a Day). Posting accounts are ready: X and Bluesky, both under Dan Berle, with the same bio, set up by Dan after a guided walkthrough. Posting time set to Mon, Wed and Thu at 8:30 am ET on both platforms, to be adjusted from early engagement data; recorded in AUDIENCE_PLAN.md, PUBLISHING.md and pip-90. Follow-up: the bio doesn't link the Substack, so pip-89's pinned post carries the link.

## 2026-12-28

- **Session:** Settled the audience plan decisions (PIP-86). AUDIENCE_PLAN.md is active, and Chart of the Day runs 3 a week on X and Bluesky. Carried the decisions into PIP-18, PIP-41, PIP-88, PIP-89, PIP-91, PIP-94 and PIP-95, and moved the X post review into PIP-87. Reviewed the 12 live X posts: Dan deleted 8, none count, and the Phase 1 count starts the week of Jan 5. Three charts return refreshed (PIP-87). Walked through the Bluesky setup (PIP-41, waiting on Dan).
  - **Come back to:** The PIP-87 post queue (12 posts for Jan 5), in its own session.
- **PIP-86 Done:** Audience plan: settle the open decisions and update the strategy docs (Chart a Day). Recorded Dan's answers to the ten audience-plan decisions (2026-12-28) in AUDIENCE_PLAN.md, which is now active and listed in docs/strategy/README.md. PUBLISHING.md and the ROADMAP Phase 1 exit now say Chart of the Day, 3 a week, on X and Bluesky. Affected m-14 tasks and the panel-launch-channels and followup-sessions memories updated. Decision 3 (keep the live X posts or not) is deferred to a review in pip-88.

## 2026-12-24

- **Session:** Reran the first panel analysis on the published v2026.2 download with all 13 sectors (pip-16) and drafted the launch materials (pip-17). The launch now points to Zenodo only and the thread goes to X first, Bluesky later (pip-15, pip-18). The public repo's quickstarts read downloaded files and list their dependencies (dberle22/metro_micro_panel#3, merged). pip-18 posting is Dan's.
  - **Come back to:** A deeper look at why manufacturing towns are over-represented among the most concentrated areas (Dan, 2026-12-22); not a task yet.
  - **Come back to:** The Cloud-Native Geospatial Forum architecture write-up isn't drafted; it's needed before pip-18 AC 4 closes.
- **PIP-17 Done:** Panel: launch materials (plan Epic 6) (Public Panel). Drafted the v2026.2 launch materials in public-cbsa-panel/launch/: a 100-word dataset description, a copy-and-paste DuckDB quickstart that downloads one Parquet file from Zenodo record 25484415 and returns the 10 least diverse areas (tested in an empty folder on DuckDB 1.0.0, 1.4.1 and 2.0.1), the rows-returned snippet, and copy for Data Is Plural, NICAR-L, an X thread (Bluesky later), a Cloud-Native Geospatial Forum intro and LinkedIn (held for a usage story), plus POSTING_CHECKLIST.md for pip-18. Every claim reproduces from v2026.2; no remote endpoint is offered. Per Dan's decisions the launch points to Zenodo only and the thread goes to X first; the spec, build plan and pip-15/pip-18 were updated. The example quickstarts (SQL, Python with pandas, R) now read downloaded files and list their dependencies, merged to the public repo in PR #3. Open: the CNG architecture write-up itself is not drafted (pip-18 AC 4).

## 2026-12-22

- **PIP-16 Done:** Panel: first analysis on v2 public fields (plan Epic 6) (Public Panel). Reran the first analysis (ACS industry concentration, 2024, all 935 CBSAs) on the published v2026.2 Zenodo files, verified by md5 and verify_release.py. With all 13 sector shares, the largest sector is now named from the full set: 13 of the top 20 lead with education and health care, 6 with manufacturing, Los Alamos with professional services, each by at least 14 points. Headline kept (college and hospital towns), but the evidence now accounts for base rates: education and health care leads in 87% of all areas, and the 13 in the top 20 are the 13 highest shares nationally (37-47% vs median 24%); manufacturing leads in 10% of areas but 30% of the top 20. Updated query.sql, added largest_sector_counts.sql, updated make_chart.py (13-sector colors, v2026.2 source note), chart and README caveats. BEA GDP fields excluded pending pip-21. Queries tested on DuckDB 1.x and 2.x; the chart script needs pandas and matplotlib, outside the panel env.

## 2026-12-21

- **PIP-23 Done:** Panel: build and publish v2 (full industry breakdown) (Public Panel). Published v2026.2 as a new Zenodo version (record 25484415, DOI 10.5281/zenodo.25484415) under concept DOI 10.5281/zenodo.23020705, through the pip-20 workflow: candidate built and compared with the v2026.1 download, Dan approved the changelog and diff, the approved rebuild passed check_release.py, and Dan uploaded it. The release adds the nine remaining ACS industry shares (13 total) and publishes Española, NM 2018 as documented NULLs; row counts and every other carried-over value are unchanged. The published files match the approved build byte for byte and pass the public verifier; v2026.1 is untouched. The companion GitHub release v2026.2 and the public docs are live on dberle22/metro_micro_panel. Follow-up already tracked: pip-16 (analysis on v2 fields) and pip-83 (v3 ACS refresh).

## 2026-12-20

- **PIP-82 Done:** Foundations: restore the local warehouse and the panel's Python environment (uv). The panel now has a reproducible uv environment (pyproject.toml + committed uv.lock, Python 3.12) covering the release builder and the public verifier. Setup is `uv sync --project public-cbsa-panel`, documented in BUILD.md, the panel README and the root README. The builder's required lineage ledger had never been committed (root .gitignore ignored *.csv) and was missing; it is rebuilt from the published v2026.1 manifest and now committed. Proof: the verifier passes on the v2026.1 download, and a warehouse-built candidate matches v2026.1 on every cell, manifest field and coverage-report line. Left In Progress until Dan reviews the PR.
- **PIP-23.2 Done:** Panel: publish all 13 ACS industry sector shares in v2. v2026.2 publishes all 13 ACS C24030 sector shares, with C24030 line lineage in the table docs, audit references and lineage ledger, plus methodology and changelog. A contract-declared share-family check fails the build unless every row's shares sum to 1 and their squares sum to the HHI; verified on the candidate to 3e-16. Contract version v2026.2 (Dan's choice), status candidate_pending_review until approval. Left In Progress until Dan reviews the PR.
- **PIP-23.1 Done:** Panel: replace Española, NM 2018 NaN values with documented nulls in v2. v2026.2 publishes documented NULLs for Española, NM 2018 instead of NaN, and the build now fails on any NaN or infinity. A keyless data.census.gov lookup plus ACS errata note 125 show Census suppressed Rio Arriba County's 2014-2018 income and employment estimates, so no real values exist; pip-83.1 should record that and close rather than re-run the ETL. The exception lives in the contract, is self-checking (fails once real values appear) and is documented in the table docs, Methodology, coverage report, changelog, RELEASES.md and the public README. Left In Progress until Dan reviews the PR.
- **PIP-83.1 Done:** Panel: restore real Española, NM 2018 values through the ETL. Census has no 2018 ACS 5-year values for Rio Arriba County: ACS errata note 125 (data collection error) suppressed the county's 2014-2018 income, earnings, labor force and employment estimates. Confirmed via data.census.gov on 2026-12-20 (C24030 and B19013 return no 2018 data; 2017 and 2019 do). The NaN is not a pipeline loss, so there is nothing for the ETL to fix. AC #2 and #3 apply only if the values existed and are left unchecked as not applicable. v2026.2 and later publish documented NULLs for Española 2018. Closed by Dan, 2026-12-20.

## 2026-12-19

- **PIP-14 Done:** Panel: GitHub release v2026.1 and metadata check (plan Epic 5) (Public Panel). Published the companion GitHub release v2026.1 on dberle22/metro_micro_panel (tag on 32a9e0a, merge of PR #1). The release notes say Zenodo is canonical, link the version DOI (10.5281/zenodo.23020706) and the concept DOI (10.5281/zenodo.23020705), and attach no data files. Before releasing, Dan turned off the Zenodo GitHub integration so the release would not create a duplicate Zenodo record titled as the dataset. Verified: no webhook on the repo, and Zenodo still holds 1 version and no GitHub-archived record. The live metadata check passed on 2026-12-19: both DOIs resolve to record 23020706; Zenodo shows v2026.1, CC BY 4.0, Dataset, 7 files; the GitHub citation box and the license and attribution links work. The result is recorded in RELEASES.md in both repos, and the stale 'Unreleased v2026.1' CHANGELOG heading is fixed.

## 2026-12-15

- **Session:** Wrote [WORK_HISTORY.md](WORK_HISTORY.md), a record of finished work since May by initiative. Updated [CONVENTIONS.md](CONVENTIONS.md) so build plans link Backlog.md tasks instead of carrying checkbox lists. Moved Stoop's frozen sprint backlog onto the board as paused tasks: pip-60 (v2 planning, promoted from draft-46) gates pip-61 to pip-81 across six Stoop milestones. Started this log and the hook that writes to it.
  - **Come back to:** pip-39 (engine plan reconciliation) is in Review, waiting on Dan. Done: Dan approved it the same day (below).
  - **Come back to:** Step 5 of the Backlog.md setup, slimming STATUS.md and ROADMAP.md so they point at board filters. Done the same day (below).
- **PIP-39 Done:** Reconcile engine build plans with delivered work (Deep Dive Program). Reconciled the Geography, Infrastructure and POI engine plans against what consumers delivered. Ticked 13 items with evidence from the consumer plans (Geography s10 Place-to-CBSA membership, s8 consumer integration; Infrastructure Richmond and Jacksonville run; POI supply to Q4), rewrote 7 only-when items as conditional guidance without checkboxes, and pointed promotion and unchanged-interface recording to pip-40. Rewrote build_sequence.md Where we are as a current table linked to Backlog.md tasks, and removed the matching open question from docs/STATUS.md. Verified: zero open checkboxes remain in the three engine plans. Risk: ZCTA allocation has no consumer yet, noted in the Geography plan rather than tracked.
- **Session:** Step 5, the last step of the Backlog.md setup. [STATUS.md](STATUS.md) keeps one row per area with its status and where it stands; its Next column became the board filter for each area, with a short guide to reading the board. [ROADMAP.md](ROADMAP.md) replaced Now/Next/Later with the three phases from the December work plan, naming initiatives and epics rather than tasks; Chart a Day moved from Later to Phase 1, and the panel's release work sits in Phase 2.
  - **Come back to:** Confirm the panel's release hygiene (GitHub tag, citation check) belongs in Phase 2 rather than now. Decided: now. pip-14 and pip-15 moved to Phase 1, and pip-14 is the first branch after this one.

## 2026-12-14

- **Session:** Parked Stoop ([decision](decisions/2026-12_park-stoop.md)) and added the December architecture and work-plan reviews ([review/](review/)). Set up Backlog.md (task prefix `pip`, a Review status, one label per area, initiatives as projects) and moved every plan's open work onto it in three batches: pip-1 to pip-59 plus pip-4.1 to pip-4.4, 47 drafts and 8 milestones. Reconciled the engine build plans with what their consumers delivered (pip-39, now in Review).
  - **Come back to:** Chart a Day posting cadence and platforms, as its own session before the first posts go out. The roadmap default is Bluesky first, X after 30 posts (pip-44).
  - **Come back to:** A full review of the IRS migration source before it goes into the warehouse: suppression of pairs under 20 returns, the October direction fix, county totals against pairs (pip-4.3, pip-9).
  - **Come back to:** A release calendar for upstream sources (ACS, BEA, HUD FMR, delineations), feeding the panel release schedule and the vintage check (pip-19).
  - **Come back to:** Revisit data sources and new data, once posts are going.
