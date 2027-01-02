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

## 2027-01-02

- **Session:** Closed out the growth ranking after publication (PIP-7). In the vault, `Growth Ranking.md` now holds the published text, the outline moved to `drafts/`, and the Series Overview lists Albany Part 2 (PIP-8) as next.
- **PIP-7 Done:** Growth ranking: review rounds, finals and handoff (plan Epic 7) (NY Series). Published 'Which New York Metros Are Growing?' on Substack on 2027-01-02 (https://danberle.substack.com/p/which-new-york-metros-are-growing). The four growth exhibits are final in output/ as PNG and SVG; the fifth chart is reused from the Series Intro. Finals match the published images byte for byte, and GROWTH_VISUALS.py passes marimo check --strict and a full headless run with every draft unchanged. The build plan records the review, the article checklist and the Downstate vs Rest of State component split. Question Bank, Exhibit Bank, repo context and STATUS.md are updated, and the vault has the article properties and final PNGs. The peer comparison (e3, K.6) was left out of the article and stays open for a later piece. Caveat for reuse: most of the July 2020 revision was Downstate, so the 99.7% share depends on the adjusted totals.

## 2026-12-31

- **Session:** Saved a second suggested Growth Ranking revision in Obsidian with sourced local context, a 50-state migration comparison, and Substack chart footers (PIP-7).
- **Session:** Revised that copy after Dan’s feedback, restoring his opening and statewide conclusion and trimming the local examples (PIP-7).

## 2026-12-30

- **Session:** Reviewed Dan’s first Growth Ranking draft and saved a separate suggested revision in Obsidian with local examples, historical context, and methods notes (PIP-7).

## 2026-12-29

- **PIP-41 Done:** Chart a Day: posting accounts and schedule (Chart a Day). Posting accounts are ready: X and Bluesky, both under Dan Berle, with the same bio, set up by Dan after a guided walkthrough. Posting time set to Mon, Wed and Thu at 8:30 am ET on both platforms, to be adjusted from early engagement data; recorded in AUDIENCE_PLAN.md, PUBLISHING.md and pip-90. Follow-up: the bio doesn't link the Substack, so pip-89's pinned post carries the link.
- **Session:** Expanded Dan’s Growth Ranking outline in Obsidian with verified findings, exhibit placements, a Series Intro history callback, and methods notes (PIP-7).

## 2026-12-28

- **Session:** Settled the audience plan decisions (PIP-86). AUDIENCE_PLAN.md is active, and Chart of the Day runs 3 a week on X and Bluesky. Carried the decisions into PIP-18, PIP-41, PIP-88, PIP-89, PIP-91, PIP-94 and PIP-95, and moved the X post review into PIP-87. Reviewed the 12 live X posts: Dan deleted 8, none count, and the Phase 1 count starts the week of Jan 5. Three charts return refreshed (PIP-87). Walked through the Bluesky setup (PIP-41, waiting on Dan).
  - **Come back to:** The PIP-87 post queue (12 posts for Jan 5), in its own session.
- **PIP-86 Done:** Audience plan: settle the open decisions and update the strategy docs (Chart a Day). Recorded Dan's answers to the ten audience-plan decisions (2026-12-28) in AUDIENCE_PLAN.md, which is now active and listed in docs/strategy/README.md. PUBLISHING.md and the ROADMAP Phase 1 exit now say Chart of the Day, 3 a week, on X and Bluesky. Affected m-14 tasks and the panel-launch-channels and followup-sessions memories updated. Decision 3 (keep the live X posts or not) is deferred to a review in pip-88.
- **Session:** Recorded Dan's approval of the intercensal Growth Ranking opener and closed PIP-98. The approved opener goes into the PIP-7 final exports.

- **Session:** Prepared the Growth Ranking article outline from the vault outline, verified the figures and draft exhibits, and brought the reading order and methods notes to Dan for review (PIP-7). The revised opener awaits approval (PIP-98).

- **Session:** Landed and verified the Census intercensal workbook in staging and Silver, then rendered and inspected a second Growth Ranking opener for Dan's review. Both locked Growth Ranking notebooks passed strict checks and headless runs (PIP-98).

- **Session:** Created and scoped the Census intercensal totals ingest and revised Growth Ranking opener ahead of the final handoff (PIP-98, PIP-7).
- **Session:** Recorded Dan’s approval of the remaining Growth Ranking drafts and noted Census’s intercensal guidance for final review (PIP-6, PIP-7).
- **Session:** Recorded approval of the labeled county map and built and verified the peer comparison, PEP component chart and New York–US opener for Dan’s review (PIP-6).
- **Session:** Added four metro name tags to a second version of the county growth map for Dan’s review (PIP-6).
- **Session:** Recorded approval of the e1 growth ranking and rendered the e2 county growth map with metro and micro outlines for Dan’s review (PIP-6).
- **Session:** Recorded the print exhibit choices and ACS window, shared the ranking inputs between notebooks, and rendered the e1 print draft for review (PIP-6).
- **Session:** Opened PIP-6 and prepared the exhibit shortlist, peer recommendation and ACS window decision for Dan’s review.
  - **Come back to:** Do sudden changes in local immigration, national political messaging and exposure to different immigration policies help explain polarization? Over July 2012–July 2022, median net international migration was 2.27% of starting population in states Biden won in 2020 and 1.56% in states Trump won. Florida ranked first and Texas seventh. Use local changes and survey attitudes to test the question. [PEP comparison](../metro-deep-dive-program/issues/ny_state/rankings_and_analyses/growth/GROWTH_VISUALS_BUILD_PLAN.md#qs4-review--2026-12-28) · [FEC 2020 results](https://www.fec.gov/resources/cms-content/documents/federalelections2020.pdf#page=12) · [Hopkins on local change and national rhetoric](https://www.cambridge.org/core/journals/american-political-science-review/article/abs/politicized-places-explaining-where-and-when-immigrants-provoke-local-opposition/2E1DEBDEA57191252E61B41084AFA348)
- **Session:** Recorded Dan’s approval of the growth components exploration and checked New York’s international and domestic migration against the other 49 states (PIP-5).
- **Session:** Built and verified the growth components, nativity, annual population and IRS comparison views. Recorded the July 2020 PEP revision separately, added the ACS and PEP comparison, and brought the QS4 reads to Dan’s review gate (PIP-5).
- **Session:** Recorded Dan’s approval of the growth maps and confirmed that the Downstate seed matches the New York metro’s 10 New York counties (PIP-3).
- **Session:** Built and verified the county and CBSA growth maps and the Downstate and Rest of State table. Recorded the QS2 reads and brought both map candidates to Dan for review (PIP-3).
- **Session:** Closed the reviewed peer exploration (PIP-2), carried the print definition into exhibit selection (PIP-6), and saved the browser notebook launcher (PIP-97).
- **Session:** Added the nested NY Series uv environment to the local VS Code discovery paths and documented the refresh command (PIP-85).
- **Session:** Moved NY Series notebooks to a locked uv project, synced the workspace kernel, and verified the growth ranking and peer comparisons with it (PIP-85).
- **Session:** Fixed the growth notebook’s invalid marimo width setting and reran the ranking and peer checks (PIP-2).
- **PIP-85 Done:** NY Series: migrate notebook environment to uv (NY Series). Added the NY Series uv project and lockfile and created its Python 3.12 workspace kernel. A locked sync, marimo check, and the headless growth notebook passed, including 27 ranking rows and 39 peer comparisons. Documented interpreter selection and warehouse configuration. Albany end-to-end verification requires its local POI output, which is absent on this checkout.
- **PIP-2 Done:** Growth ranking: peers, K.6 (plan Epic 2) (NY Series). Built and verified all five QS3 views and 39 comparison rows. Eight of 12 metros with all three comparisons trailed every median, and four flipped signs. Dan approved the notebook and requested closure on 2026-12-28. The print definition is carried into exhibit selection under PIP-6.
- **PIP-97 Done:** NY Series: save the marimo browser launcher (NY Series). Saved the locked NY Series marimo browser command as scripts/start_ny_notebook.sh and documented notebook selection and Ctrl+C shutdown. Verified the launcher served the growth notebook on loopback and stopped on SIGINT.
- **PIP-3 Done:** Growth ranking: geography, QS2 (plan Epic 3) (NY Series). Built and verified the county and CBSA population growth maps and the Downstate, NYC and Rest of State table. Both maps have complete geometry coverage, and county totals match all eight regional benchmark values. The New York metro’s 10 New York counties accounted for 99.7% of statewide net growth. The Rest of State added 853 people, with gains visible in the Mid-Hudson Valley and Albany area. Dan approved QS2 on 2026-12-28. Exhibit selection is tracked in PIP-6.
- **PIP-5 Done:** Growth ranking: components of change, QS4 (plan Epic 5) (NY Series). Built and verified the QS4 components, nativity, annual population and IRS views, plus the ACS–PEP comparison and ACS about-flat flag. All 465 full-year component balances reconciled, and the decade components plus the July 2020 revision match the endpoint stock changes. Dan approved the exploration on 2026-12-28 and highlighted the PEP components chart. New York ranked fourth in net international migration and had the largest net domestic loss among the 50 states. Exhibit selection is tracked in PIP-6.
- **PIP-6 Done:** Growth ranking: exhibit selection and print build (plan Epic 6) (NY Series). Built, verified and reviewed all five Growth Ranking print drafts. The selected exhibits are the ACS ranking, labeled county map, Buffalo and Watertown peer panels, PEP components through July 2025, and New York–U.S. PEP opener. Both notebooks passed strict marimo checks and full headless runs, and all exported PNGs were inspected. Dan approved the drafts. Final exports and handoff are tracked in PIP-7.
- **PIP-98 Done:** Ingest 2010–2020 intercensal population totals and update the Growth Ranking opener (Foundations). Loaded and verified all 684 official intercensal population values in Foundations staging and Silver across 57 geographies and 12 dates. Both locked Growth Ranking notebooks passed strict marimo checks and headless runs. Dan approved the intercensal opener for PIP-7. The July 2025 growth rates are +1.23% for New York and +8.73% for the U.S.

## 2026-12-27

- **Session:** Completed PEP Silver and the 2023 CBSA rollup, landed IRS county totals through the 2023–2024 filing pair, and cleared the exact Albany reconciliation. Verified 2014 and 2024 ACS 5-year population and nativity against county sums. Dan chose PEP for annual population, existing ACS 5-year for the ranking and endpoint nativity, and the descriptive about-flat rule (PIP-4.2, PIP-4.3, PIP-4.4, PIP-4).
  - **Come back to:** ACS 1-year nativity if a later piece needs an annual series.
- **PIP-4.4 Done:** Growth ranking: verify PEP and existing ACS coverage (plan Epic 4d) (NY Series). Reviewed available PEP and ACS coverage with Dan. The current piece uses PEP annual population and components and existing ACS 5-year endpoint population and nativity. Deferred annual ACS nativity and the B01003 MOE pull. The plan and PIP-5 use the descriptive about-flat rule for changes under 1%.
- **PIP-4.2 Done:** Growth ranking: PEP components of change into foundations (plan Epic 4b) (NY Series). Landed Census PEP V2020/V2025 in county Silver and on 2023 CBSA boundaries in Gold. All 480,933 Silver keys and 143,055 Gold keys are unique. County accounting, July 2020 vintage separation, independent CBSA sums and New York coverage passed. All 27 NY CBSAs have complete annual stock and component coverage. Dan cleared staging on 2026-12-27.
- **PIP-4.3 Done:** Growth ranking: IRS county totals into foundations, staging half of N11 (plan Epic 4c) (NY Series). Landed and verified national IRS county in/out totals for destination years 2012–2024, including the two latest releases and the new matching-series indicator. All 372 New York keys matched the Albany 2018–2022 extract exactly. QS4 reads the reviewed warehouse table. PIP-9 owns the N11 net-metric rebuild and frame rerun.
- **PIP-4 Done:** Growth ranking: foundations ingest of PEP and IRS county totals (plan Epic 4) (NY Series). Completed all four subtasks and recorded all three scope decisions in the locked build plan. PEP V2020/V2025 covers all 27 NY CBSAs on 2023 boundaries. National IRS county totals extend through 2023–2024 with the method break flagged and exactly match all 372 Albany reference keys in 2018–2022. Dan approved PEP for annual views and existing ACS 5-year for endpoint estimates. Deferred ACS 1-year nativity and B01003 MOEs, with the descriptive about-flat rule recorded in PIP-5.

## 2026-12-24

- **Session:** Recorded Dan's spec approval, staged 54,304 PEP rows for V2020 and V2025, and verified NY totals against the separate Census state files. PEP awaits the staging review. Verified that IRS county files extend through 2023–2024 and flagged the 2022–2023 matching change for the IRS scope decision (PIP-4.1, PIP-4.2, PIP-4.3).
- **Session:** Closed the reviewed QS1 ranking (PIP-1) and verified all three peer comparisons, five QS3 views, and agreement across definitions for Dan’s review (PIP-2).
- **Session:** Built the 27-area NY growth ranking, verified both ACS endpoints against the 2023 county rollup, and recorded QS1 findings and methods checks for Dan’s review (PIP-1).
- **Session:** Verified Census county PEP V2020 and V2025 file availability, drafted the Growth Ranking foundations ingest spec with the July 2020 seam and IRS reconciliation design, and added the foundations roadmap entry. Spec and source choices are awaiting Dan's approval (PIP-4, PIP-4.1).
- **Session:** Reran the first panel analysis on the published v2026.2 download with all 13 sectors (pip-16) and drafted the launch materials (pip-17). The launch now points to Zenodo only and the thread goes to X first, Bluesky later (pip-15, pip-18). The public repo's quickstarts read downloaded files and list their dependencies (dberle22/metro_micro_panel#3, merged). pip-18 posting is Dan's.
  - **Come back to:** A deeper look at why manufacturing towns are over-represented among the most concentrated areas (Dan, 2026-12-22); not a task yet.
  - **Come back to:** The Cloud-Native Geospatial Forum architecture write-up isn't drafted; it's needed before pip-18 AC 4 closes.
- **PIP-17 Done:** Panel: launch materials (plan Epic 6) (Public Panel). Drafted the v2026.2 launch materials in public-cbsa-panel/launch/: a 100-word dataset description, a copy-and-paste DuckDB quickstart that downloads one Parquet file from Zenodo record 25484415 and returns the 10 least diverse areas (tested in an empty folder on DuckDB 1.0.0, 1.4.1 and 2.0.1), the rows-returned snippet, and copy for Data Is Plural, NICAR-L, an X thread (Bluesky later), a Cloud-Native Geospatial Forum intro and LinkedIn (held for a usage story), plus POSTING_CHECKLIST.md for pip-18. Every claim reproduces from v2026.2; no remote endpoint is offered. Per Dan's decisions the launch points to Zenodo only and the thread goes to X first; the spec, build plan and pip-15/pip-18 were updated. The example quickstarts (SQL, Python with pandas, R) now read downloaded files and list their dependencies, merged to the public repo in PR #3. Open: the CNG architecture write-up itself is not drafted (pip-18 AC 4).
- **PIP-4.1 Done:** Growth ranking: scope and spec the foundations ingest (plan Epic 4a) (NY Series). Dan approved the Growth Ranking foundations spec on 2026-12-24. Verified the official V2020 and V2025 county CSVs and recorded the July 2012–July 2022 component window, July 2020 break, table grains and review checks in foundations/etl/PEP_COMPONENTS_SPEC.md. Added PIP-4 to the foundations roadmap. The IRS endpoint question is open for PIP-4.3, and the annual ACS decision follows verified PEP coverage.
- **PIP-1 Done:** Growth ranking: exploration setup and the K.2 ranking (plan Epic 1) (NY Series). Built the three growth queries and QS1 exploration for all 27 NY CBSAs, with views 1a–1e and methods 5a/5d. All 54 warehouse totals matched complete 2023 county rollups, and NY State and US rates reproduced the Phase 0 probe at its reported precision. Dan approved the ranking and reads on 2026-12-24.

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
