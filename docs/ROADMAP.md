# Roadmap

**Status:** Active
**Updated:** 2026-12-15
**Supersedes:** `ROADMAP.md` and `PLATFORM_ROADMAP.md` (archived in [archive/2026-09_platform_roadmaps/](archive/2026-09_platform_roadmaps/))

Strategy and sequencing across areas: what comes first and why. Where each area stands is in [STATUS.md](STATUS.md). The tasks themselves are on the Backlog.md board, so this file names initiatives and epics (milestones) rather than listing tasks.

---

## Strategic frame

- **Foundations is infrastructure.** It's complete enough for current work. New sources and promotions happen when a consumer pulls them ([foundations/ROADMAP.md](../foundations/ROADMAP.md)).
- **Metro Deep Dive is the destination product**: long-form, comparable market work, starting with a [series on New York State](decisions/2026-09_ny-series-first.md). The program works backward from the issue to analyses to engines, and the Intelligence Framework routes which analyses a market gets ([program](../metro-deep-dive-program/metro_deep_dive_program.md)).
- **Chart a Day is the heartbeat.** Short posts, sourced first from the New York pieces, keep a publishing rhythm between long pieces. It's the first part of Publisher to restart; the chatbot follows later.
- **The public panel makes the platform's harmonization work visible and citable.** It's the first public artifact, and future releases grow from Gold in narrow, validated steps.
- **Exploration is where discovery starts.** Finished work gets promoted out rather than living there.
- **Area Explorer, the chatbot and Stoop are paused**, not abandoned. Each can resume without rebuilding its data. Publishing strategy is in [strategy/PUBLISHING.md](strategy/PUBLISHING.md).

The Intelligence Framework (phases 0–7) is finished: CBSA frames, Cross-Frame, trajectory and tract/ZCTA zones are promoted to `mart_intelligence`. What remains is consumer-side review, through the Deep Dive's Position analyses.

## Phases

Set in the [December work plan](review/2026-12_work_plan.html) from Dan's order of 2026-12-12: get the writing and the charts moving, then the releases, then the plumbing. Phases end on exit criteria, not dates.

### Phase 1: Restart the rhythm (now)

Finish the Growth ranking piece, restart Chart a Day from the New York pieces, and finish the panel's v2026.1 release on its other sites.

| Initiative | Epics |
|---|---|
| NY Series | NY: Growth Ranking |
| Chart a Day | Chart a Day: restart (posting starts before the runner is built) |
| Public Panel | Panel: v2026.1 launch, release half: the GitHub release and metadata check (pip-14) and the Source Cooperative mirror (pip-15) |

**Exit:** Growth is published, 10 or more Chart of the Day (formerly Chart a Day) posts are live, and the cadence of 3 posts a week on X and Bluesky has held for 4 weeks in a row ([audience plan](strategy/AUDIENCE_PLAN.md), decided 2026-12-28).

### Phase 2: Stabilize and widen

| Initiative | Epics and work |
|---|---|
| NY Series | NY: Albany Part 2, then What Is Upstate (draft-1). The rest of the series follows: a rotation of metro deep dives, statewide analyses and regional arguments, with New York City as the finale |
| Chart a Day | Chart a Day: runner; warehouse questions join the post mix |
| Foundations | Semantic layer alignment pass (pip-54), which also makes warehouse questions trustworthy |
| Public Panel | Panel: v2026.1 launch, outreach half: the first analysis and outreach (pip-16 to pip-18). Then a published release calendar and Panel: v2 |

**Exit:** a second NY piece is out, warehouse questions are in the post mix, the semantic validator runs, and a release calendar is published.

**Alongside both phases,** pulled by the NY pieces as they need them: Position: interactive review (Intelligence) and Explanation: close out Q1 to Q4 (Deep Dive Program), plus promotions into Foundations as engines reach two unchanged consumers (pip-40).

### Phase 3: Later

Starts when a product needs the build to be repeatable or hosted: a public chatbot, a public dashboard, or a release refresh. Build automation and a cloud warehouse belong here, because the source data changes slowly. The paused areas resume from here unless a priority call brings one forward.

## Resuming a paused area

| Area | First step on return | Blocked on |
|---|---|---|
| Chatbot (in Publisher) | pip-59: wire the theme, intelligence and question catalogs into the query pipeline | Cloud warehouse and an auth decision before any public deploy |
| Area Explorer | pip-58: end-to-end verification run of the internal CBSA app | Semantic layer alignment pass and cloud warehouse for the public app |
| Stoop | pip-60: v2 planning; every other Stoop task waits on it | A shared Points pipeline for new markets; a product decision for Search |
| Richmond | Reuse what the New York series formalizes | Nothing; it's a priority call |

## Open strategic questions

- **Chatbot access:** open to the public, or shared link only? (Open since July.)
