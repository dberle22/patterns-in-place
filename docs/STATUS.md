# Status

**Updated:** 2027-01-02

One row per folder area: whether it's active and where it stands. Update a row when an area changes status or finishes a milestone. Agents: read this before starting work in an area.

Open work isn't listed here. It's on the Backlog.md board, and each row gives its filter. Sequencing across areas is in [ROADMAP.md](ROADMAP.md); finished work is in [WORK_HISTORY.md](WORK_HISTORY.md).

| Area | Status | Where it stands | Open work |
|---|---|---|---|
| `metro-deep-dive-program/` | Active | First published work is the [New York series](decisions/2026-09_ny-series-first.md): the Series Intro, Albany Part 1 and the growth ranking are out, and POIs and OSM context layers cover all of New York. Richmond is paused; its work proved the engines and analyses. Position is implemented, with interactive review pending. Explanation: Q6, Regional Role and Catchment are complete; Q1 to Q4 are mid-build. Thematic A1 to A10 are scaffolds. Per-analysis detail: [build_sequence.md](../metro-deep-dive-program/docs/build_sequence.md); NY entry point: [repo context](../metro-deep-dive-program/issues/ny_state/upstate_downstate_repo_context.md) | `-l mdd-program`; initiatives NY Series, Deep Dive Program, Intelligence |
| `public-cbsa-panel/` | Active | **v2026.2 published on Zenodo, 2026-12-21** ([DOI 10.5281/zenodo.25484415](https://doi.org/10.5281/zenodo.25484415)), adding all 13 ACS industry shares; v2026.1 (2026-09-28) stays as published. GitHub releases `v2026.1` and `v2026.2`. Outreach and v3 (ACS refresh) remain | `-l panel` |
| `foundations/` | Active | 22 Gold tables, governed geography marts, Intelligence Framework promoted. Work is pulled by consumers ([ROADMAP.md](../foundations/ROADMAP.md)) | `-l foundations` |
| `exploration/` | Active | Intelligence Framework phases 0 to 7 complete and promoted to `mart_intelligence`; its method now lives in [methodology/intelligence_framework/](methodology/intelligence_framework/README.md). National EDA; TX school districts | `-l exploration` |
| `metro-deep-dive/` | Legacy | Retiring into the program. Still live: the research tool, and `metro-area-explorer/` code the program depends on ([README](../metro-deep-dive/README.md)) | None; the retirement review is draft-47 |
| `area-explorer/` | Paused since 2026-07 | Internal CBSA app (Phase 1) built but never verified end to end. Public app, county explorer and zone layer not started | `-l area-explorer`; first step on return is pip-58 |
| `publisher/` | Paused since 2026-07; Chart a Day restarts in Phase 1 | Chart a Day ran 28 questions (q001 to q028), none posted. Chatbot works locally, not deployed. Housing and vacancy content drafted, not published | `-l publisher`; initiatives Chart a Day, Publisher |
| `stoop/` | Paused since 2026-06; [parked](decisions/2026-12_park-stoop.md) 2026-12-14 | Stoop Explore v1 is live (NYC). Stoop Search is scaffolded only | `-l stoop`; everything waits on pip-60, v2 planning |

## Reading the board

The filters above go after `backlog task list`, with `--exclude-status Done --plain`. For example, `backlog task list -l panel --exclude-status Done --plain`.

| To see | Run |
|---|---|
| The whole board | `backlog board`, or `backlog browser` for the web view |
| Work that can start now | `backlog task list --ready --exclude-status Done --plain`; skip tasks labeled `paused` |
| One initiative | `backlog task list --project "NY Series" --plain` |
| One epic | `backlog task list -m "NY: Growth Ranking" --plain`; `backlog milestone list` names them all |
| Waiting on Dan | `backlog task list -s Review --plain` |
| Ideas not yet scheduled | `backlog draft list --plain` |
