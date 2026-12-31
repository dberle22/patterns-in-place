# Work History

**Status:** Active
**Updated:** 2026-12-28

What has been finished in this repo since it started in May 2026, by initiative. Each line is one delivered piece of work at about the size of an epic, with the month it landed and where the detail lives. The line-by-line record (about 1,900 ticked items) stays in the plans and archives linked here.

- **Open work** is on the Backlog.md board: `backlog board`, or `backlog task list --project "<initiative>" --plain`.
- **Session by session**, what changed and what's next goes in [WORKLOG.md](WORKLOG.md).
- **This file** gets a line when a milestone closes or a task delivers something someone will look for later.

## How to add a line

Add it at the end of its initiative's section, oldest first:

```markdown
- **YYYY-MM** What was delivered, in one sentence. [Where the detail lives](path) (pip-N)
```

Dates are the month the work landed on `main`. Most work before December was merged as squashed pull requests, so a month can be later than when the work was done; where a plan records its own completion date, that date is used.

---

## Timeline

| Month | What landed |
|---|---|
| 2026-05 | Repo started; [monorepo and single warehouse](decisions/2026-05_monorepo-and-single-warehouse.md) decided. Chatbot QA tuning loops (in the Publisher repo, before it moved in) |
| 2026-06 | Foundations platform build-out (staging → Silver → Gold, 20+ new sources). Intelligence Framework phases 0–5. Area Explorer internal app built. Stoop paused. Decisions on the [Deep Dive format](decisions/2026-06_deep-dive-format.md), [audience](decisions/2026-06_metro-deep-dive-audience.md) and [three frames](decisions/2026-06_three-intelligence-frames.md) |
| 2026-07 | Intelligence phases 6–7 and the zone model; AQI metric swap. Python chart engine phases 1–4; Chart a Day ran q001–q028. Housing and vacancy content drafted. Deep Dive Research Tool. [Fixed-spine decision](decisions/2026-07_deep-dive-fixed-spine.md). Publisher and Area Explorer paused |
| 2026-08 | Richmond, Industry Explorer and Place Intelligence MVPs; AI inversion analysis. [Program structure decision](decisions/2026-08_deep-dive-program-structure.md) |
| 2026-09 | Metro Deep Dive program built: engines, Position and Explanation analyses. County-first CBSA refresh. **Public panel v2026.1 published on Zenodo (09-28).** Stoop and Publisher moved into the monorepo. [NY series first](decisions/2026-09_ny-series-first.md), [panel scope](decisions/2026-09_public-panel-scope.md) and [documentation approach](decisions/2026-09_documentation-approach.md) decided |
| 2026-10 | Documentation overhaul; notes vault retired. Site Intelligence workbook and client brief. ACS labor and IRS migration data fixes, with the zone rerun and frame rescore |
| 2026-11 | **NY Series Intro and Albany Part 1 published.** NY statewide POIs and OSM context layers. NY series folder restructured |
| 2026-12 | Growth ranking visuals plan. [Stoop parked](decisions/2026-12_park-stoop.md). Architecture and work-plan reviews. Backlog.md set up and all open work moved onto it; engine plans reconciled (pip-39) |

---

## NY Series

The first published Metro Deep Dive work ([decision](decisions/2026-09_ny-series-first.md)). Entry point: [upstate_downstate_repo_context.md](../metro-deep-dive-program/issues/ny_state/upstate_downstate_repo_context.md).

- **2026-11** NY series baseline: question bank, exhibit bank, program glossary, region definitions and the county region seed. [ny_state/](../metro-deep-dive-program/issues/ny_state/README.md)
- **2026-11** Series Intro ("What New York Is") built and published: regions and CBSAs map, two-New-Yorks population map, population rank over time, state benchmark, and the shared canal, Adirondack and infrastructure layers. [WHAT_NY_IS_VISUALS_BUILD_PLAN.md](../metro-deep-dive-program/issues/ny_state/primer/series_intro/WHAT_NY_IS_VISUALS_BUILD_PLAN.md)
- **2026-11** Albany Part 1 (Lens 1) built and published: who belongs and how far Albany reaches, center or four cities, how the metro is assembled, what kind of market it is. The Lens 2 exploration started alongside it. [ALBANY_LENS1_VISUALS_BUILD_PLAN.md](../metro-deep-dive-program/issues/ny_state/metro_deep_dives/albany/part_1/ALBANY_LENS1_VISUALS_BUILD_PLAN.md)
- **2026-11** Visuals build rules and the list of follow-ups that apply nationally. [VISUALS_BUILD_RULES.md](../metro-deep-dive-program/issues/VISUALS_BUILD_RULES.md), [NATIONAL_FOLLOWUPS.md](../metro-deep-dive-program/issues/NATIONAL_FOLLOWUPS.md)
- **2026-11** Statewide POIs for every NY CBSA and the non-CBSA counties, with a batch runner and an append-only publish; OSM context polygons and place-like anchors in their own tables. [NY_STATEWIDE_DATA_BUILD_PLAN.md](../metro-deep-dive-program/issues/ny_state/NY_STATEWIDE_DATA_BUILD_PLAN.md)
- **2026-11** Series folder restructured to mirror the writing vault; open issues surfaced for new agent sessions.
- **2026-12** Growth ranking visuals plan written, with its epics now on the board (milestone *NY: Growth Ranking*). [GROWTH_VISUALS_BUILD_PLAN.md](../metro-deep-dive-program/issues/ny_state/rankings_and_analyses/growth/GROWTH_VISUALS_BUILD_PLAN.md)
- **2026-12** Growth Ranking foundations ingest spec approved, including the PEP vintages, July 2020 seam, and source review gates (PIP-4.1). [PEP_COMPONENTS_SPEC.md](../foundations/etl/PEP_COMPONENTS_SPEC.md)
- **2026-12** County PEP components and the 2023 CBSA rollup landed, covering all 27 NY CBSAs for V2020 and V2025 with an explicit July 2020 break (PIP-4.2). [Gold PEP contract](../foundations/data_dictionary/layers/gold/gold__pep_cbsa_components.md)
- **2026-12** Growth Ranking foundations inputs cleared for QS4. IRS county totals landed through destination filing year 2024 and matched Albany's published extract. The piece uses PEP for annual population and the existing ACS 5-year estimates for endpoint population and nativity (PIP-4). [Ingest spec](../foundations/etl/PEP_COMPONENTS_SPEC.md)
- **2026-12** Completed and reviewed the ACS growth ranking for all 27 NY CBSAs, with county-rollup reconciliation, a national metro benchmark, and the NYC boundary comparison. [Growth ranking findings](../metro-deep-dive-program/issues/ny_state/rankings_and_analyses/growth/GROWTH_VISUALS_BUILD_PLAN.md#qs1-reads--2026-12-24--pip-1-review) (PIP-1)

- **2026-12** Set up a locked uv project and workspace interpreter for NY Series notebooks and verified the growth ranking and peer checks. [NY Series setup](../metro-deep-dive-program/issues/ny_state/README.md#how-to-run-it) (PIP-85)

- **2026-12** Completed the NY metro peer exploration. Eight of 12 metros with all three comparisons trailed every peer median, and four changed sides. [Peer findings](../metro-deep-dive-program/issues/ny_state/rankings_and_analyses/growth/GROWTH_VISUALS_BUILD_PLAN.md) (PIP-2)

- **2026-12** Completed and reviewed the statewide county and CBSA growth maps and regional breakdown. The New York metro’s 10 New York counties accounted for 99.7% of statewide net growth. [QS2 review](../metro-deep-dive-program/issues/ny_state/rankings_and_analyses/growth/GROWTH_VISUALS_BUILD_PLAN.md#qs2-review--2026-12-28) (PIP-3)

- **2026-12** Completed and reviewed the growth components exploration, including the July 2020 PEP revision and the ACS and IRS comparisons. [QS4 review](../metro-deep-dive-program/issues/ny_state/rankings_and_analyses/growth/GROWTH_VISUALS_BUILD_PLAN.md#qs4-review--2026-12-28) (PIP-5)

- **2026-12** Built and reviewed the five Growth Ranking print drafts, including the metro ranking, labeled county map, peer examples, PEP components and New York–US opener. [Selected exhibits](../metro-deep-dive-program/issues/ny_state/rankings_and_analyses/growth/GROWTH_VISUALS_BUILD_PLAN.md#selected-exhibits) (PIP-6)

## Deep Dive Program

Engines, analyses and issues ([decision](decisions/2026-08_deep-dive-program-structure.md)). Current state per item: [build_sequence.md](../metro-deep-dive-program/docs/build_sequence.md).

**Before the program: the legacy tree** ([metro-deep-dive/](../metro-deep-dive/README.md))

- **2026-07** Deep Dive Research Tool, a Streamlit app for exploring one metro, with a feedback pass. [RESEARCH_TOOL_ROADMAP.md](../metro-deep-dive/RESEARCH_TOOL_ROADMAP.md)
- **2026-07** Four-act template and the fixed spine; Richmond chosen as the first market ([since superseded](decisions/2026-07_first-market-richmond.md)).
- **2026-08** Industry Explorer D1–D6: industry makeup and specialization, GDP clusters, job centers, infrastructure and POI overlay, peer benchmarking, and the AI exposure crosswalk. [SPEC_INDUSTRY.md](../metro-deep-dive/metro-area-explorer/industry/SPEC_INDUSTRY.md)
- **2026-08** Place Intelligence MVP for Jacksonville (catchment profile, daytime population, traffic counts, flood risk), deployed to Streamlit Cloud with a cloud data bundle. [PI_BUILD_PLAN.md](../exploration/place_intelligence/PI_BUILD_PLAN.md)
- **2026-08** AI inversion analysis: exposure measure, marimo analysis and findings spec. Continued as Thematic A1. [ai_inversion_spec.md](../metro-deep-dive/analysis_program/01_ai_inversion/ai_inversion_spec.md)

**Engines**

- **2026-09** Geography engine: locked contract, ZIP/ZCTA semantics, containment-first `mart_geography`, allocation and temporal crosswalks, region lenses (2026-09-21), Place-to-CBSA membership and Census Place analytical geometry. Consumers confirmed in pip-39 (2026-12). [GEOGRAPHY_ENGINE_BUILD_PLAN.md](../metro-deep-dive-program/engines/geography/GEOGRAPHY_ENGINE_BUILD_PLAN.md)
- **2026-09** POI engine: reproducible Overture acquisition, identity and provenance, taxonomy workflow, geography assignment and QA surfaces; first used by Q4. Moved to Overture 2026-10-21.0 in November for the NY run. [POI_ENGINE_BUILD_PLAN.md](../metro-deep-dive-program/engines/poi/POI_ENGINE_BUILD_PLAN.md)
- **2026-09** Infrastructure engine: reproducible OSM extraction, normalized features, validated geometry, Richmond and Jacksonville with a versioned handoff. [INFRASTRUCTURE_ENGINE_BUILD_PLAN.md](../metro-deep-dive-program/engines/infrastructure/INFRASTRUCTURE_ENGINE_BUILD_PLAN.md)
- **2026-09** Corridor Intelligence prototype through its method-review notebook; paused as a method reference. [CORRIDOR_INTELLIGENCE_ENGINE_BUILD_PLAN.md](../metro-deep-dive-program/engines/corridor_intelligence/CORRIDOR_INTELLIGENCE_ENGINE_BUILD_PLAN.md)
- **2026-12** Engine plans reconciled with what their consumers delivered; build sequence "Where we are" rewritten (pip-39).

**Explanation analyses** ([EXPLANATION_ANALYSES_README.md](../metro-deep-dive-program/analyses/explanation/EXPLANATION_ANALYSES_README.md))

- **2026-09** Q6 One Metro, complete: flow and center audit, Census Place hierarchy, anchor-city read, Place relationship evidence and review. [Build plan](../metro-deep-dive-program/analyses/explanation/q6_one_metro/EXPLANATION_Q6_ONE_METRO_BUILD_PLAN.md)
- **2026-09** Regional Role, Epics 1–5 (2026-09-21): region inputs audit, primary-state membership, region lenses in Geography, workbench, the market's role. [Build plan](../metro-deep-dive-program/analyses/explanation/regional_role/EXPLANATION_REGIONAL_ROLE_BUILD_PLAN.md)
- **2026-09** Catchment V1, Epics 1–5: core pattern ported, corrected profile and QA patterns, property-exploration notebook, reuse proven on Jacksonville Baymeadows. [Build plan](../metro-deep-dive-program/analyses/explanation/catchment/EXPLANATION_CATCHMENT_BUILD_PLAN.md)
- **2026-09** Q1 Supply or Demand, Epics 1–9: component mart, national and Richmond notebooks, affordability contract fix, both notebooks rebuilt as decision sequences, foundational validation. [Build plan](../metro-deep-dive-program/analyses/explanation/q1_supply_or_demand/EXPLANATION_Q1_SUPPLY_OR_DEMAND_BUILD_PLAN.md)
- **2026-09** Q2 Job Proximity: input audit, national concentration review, job-center method workbench, analytical outcomes notebook. [Build plan](../metro-deep-dive-program/analyses/explanation/q2_job_proximity/EXPLANATION_Q2_JOB_PROXIMITY_BUILD_PLAN.md)
- **2026-09** Q3 Where Growth Lands: harmonization audit, Place-to-CBSA membership, harmonized tract panel with growth horizons, growth located and summarized, growth-location read. [Build plan](../metro-deep-dive-program/analyses/explanation/q3_where_growth_lands/EXPLANATION_Q3_WHERE_GROWTH_LANDS_BUILD_PLAN.md)
- **2026-09** Q4 Daily Needs, Epics 1–4 for Richmond and Jacksonville: POI surface audit, workbench and basket catalog, spatial amenity hubs, amenity-environment typologies. [Build plan](../metro-deep-dive-program/analyses/explanation/q4_daily_needs/EXPLANATION_Q4_DAILY_NEEDS_BUILD_PLAN.md)
- **2026-10** Site Intelligence, Epics 1–5 (2026-10-07): compatibility contract, section registry and maps, internal workbook, static client brief. [Build plan](../metro-deep-dive-program/analyses/explanation/catchment/site_intelligence/SITE_INTELLIGENCE_BUILD_PLAN.md)

**Thematic analyses**

- **2026-09** A1–A10 scaffolded as provisional plans. [THEMATIC_ANALYSES_PLAN.md](../metro-deep-dive-program/analyses/thematic/THEMATIC_ANALYSES_PLAN.md)

## Intelligence

The Intelligence Framework and the Position analyses that review it. Method: [docs/methodology/intelligence_framework/](methodology/intelligence_framework/README.md).

- **2026-06** Phase 0 metric mapping, Phase 1 variable selection, Phases 2–4 Character, Livability and Opportunity frame models, Phase 5 Cross-Frame model. [INTELLIGENCE_LAYER_ROADMAP.md](archive/2026-09_intelligence_layer_roadmap/INTELLIGENCE_LAYER_ROADMAP.md) (archived)
- **2026-07** Phase 6 trajectory and divergence; Phase 7 zone methodology (LODES Silver, tract environmental closeout, DBSCAN design, national zone type model, ZCTA mart). Phases 0–7 promoted to `mart_intelligence` by the Foundations loaders; the roadmap's separate Phase 8 pass was never run. [PHASE7_PLAN.md](../exploration/intelligence_framework/phase_7_zone_methodology/PHASE7_PLAN.md)
- **2026-07** AQI metric swap for a more stable KPI (PR #1). [aqi_metric_swap_plan.md](../exploration/intelligence_framework/docs/aqi_metric_swap_plan.md)
- **2026-09** Framework method moved to `docs/methodology/`; `exploration/` keeps the build record.
- **2026-09** Position Profile, Peers and Trajectory: query contracts and marimo notebooks. [Profile](../metro-deep-dive-program/analyses/position/profile/POSITION_PROFILE_SPEC.md), [Peers](../metro-deep-dive-program/analyses/position/peers/POSITION_PEERS_SPEC.md), [Trajectory](../metro-deep-dive-program/analyses/position/trajectory/POSITION_TRAJECTORY_SPEC.md)
- **2026-09** Position Candidate Scan, Epics 1–2 and the Discovery companion. [Build plan](../metro-deep-dive-program/analyses/position/candidate_scan/POSITION_CANDIDATE_SCAN_BUILD_PLAN.md)
- **2026-09** Position Internal Structure, Parts 1–2 for Richmond. [Build plan](../metro-deep-dive-program/analyses/position/internal_structure/POSITION_INTERNAL_STRUCTURE_BUILD_PLAN.md)
- **2026-09** Time-Series engine: 50-metric trajectory panel.
- **2026-11** Phase 7 zones rerun at k = 7 on the corrected ACS unemployment rate; 83.4% of tracts keep their type, and zone names carry forward through a fixed map. Frames rescored after the IRS direction fix; clusters and peers unchanged. [IRS_FIX_RERUN_REVIEW.md](../exploration/intelligence_framework/IRS_FIX_RERUN_REVIEW.md)

## Foundations

The shared platform: ETL, warehouse, semantic layer, data dictionary, visual library. Open work: [foundations/ROADMAP.md](../foundations/ROADMAP.md).

- **2026-06** Repo set up as a monorepo around one DuckDB warehouse; Foundations migrated in. [Decision](decisions/2026-05_monorepo-and-single-warehouse.md)
- **2026-06 to 2026-09** Platform completion plan: IRS migration, Zillow, HUD CHAS and BLS QCEW finished through Gold; new sources FHFA HPI, County Health Rankings (with trends), Opportunity Zones, EPA AQI and EJScreen, FEMA NRI, EPA Smart Location, ACS broadband, disability and language, CBP and BFS, Opportunity Insights, USDA Food Access, IRS BMF, QWI, LODES, J2J, OEWS, BEA CAINC5N and USDA typology codes. 22 Gold tables. [PLATFORM_COMPLETION_PLAN.md](../foundations/archive/2026-09_platform_completion_plan/PLATFORM_COMPLETION_PLAN.md) (archived)
- **2026-06 to 2026-09** Data dictionary Silver and Gold coverage, shared field definitions. [Silver](../foundations/data_dictionary/layers/silver/checklist.md), [Gold](../foundations/data_dictionary/layers/gold/checklist.md)
- **2026-06 to 2026-11** Semantic layer catalogs: tables, metrics, joins, themes, questions and chart rules. [semantic_layer/](../foundations/semantic_layer/README.md)
- **2026-07** Visual library packaged; Python chart engine Phases 1–4: theme and standards, generated specs, prep and render for all 16 chart types, tests. [chart_engine_py/PLAN.md](../foundations/visual_library/chart_engine_py/PLAN.md)
- **2026-09** County-first CBSA refresh: county BEA GDP through 2024, a correct county-to-CBSA GDP aggregation, historical HUD Fair Market Rents. Prerequisite for the public panel. [EPIC_COUNTY_FIRST_CBSA_REFRESH.md](../foundations/archive/2026-09_county_first_cbsa_refresh/EPIC_COUNTY_FIRST_CBSA_REFRESH.md) (archived)
- **2026-09** `benchmarking_py` package for benchmark lookups. [benchmarking_py/](../foundations/benchmarking_py/README.md)
- **2026-11** ACS B23025 labor mapping fixed at every level (values were one step off), and labor layers rebuilt.
- **2026-11** IRS migration direction fixed (every flow was stored backwards); Silver and Gold rebuilt, with a direction check added to the Gold build.
- **2026-12** Census intercensal population workbook landed in staging and Silver, with 684 verified observations across 57 geographies and 12 dates (PIP-98). [Silver contract](../foundations/data_dictionary/layers/silver/silver__pep_intercensal_population.md)

## Public Panel

The first public artifact. [BUILD_PLAN.md](../public-cbsa-panel/BUILD_PLAN.md), [decision](decisions/2026-09_public-panel-scope.md).

- **2026-09** Epics 1–4: public data contract, release exporter (three ZSTD files), data and contract validation, public documentation and examples.
- **2026-09** Epic 5, part 1: **v2026.1 published on Zenodo, 2026-09-28** ([DOI 10.5281/zenodo.23020706](https://doi.org/10.5281/zenodo.23020706)). 935 CBSAs, 2012–2024: employment composition and affordability, county-derived real GDP and industry shares, two-bedroom FMR and FMR gap. [CHANGELOG.md](../public-cbsa-panel/CHANGELOG.md)

## Chart a Day

The daily chart workflow in Publisher, Track CE. [PUBLISHER_ROADMAP.md](../publisher/PUBLISHER_ROADMAP.md)

- **2026-07** CE-0 folder structure and backlog migration; CE-1 three agent skills (SQL, chart request, social copy); CE-2 first manual run; CE-3 skill iteration.
- **2026-07** 28 questions (q001–q028) run manually end to end through the Python chart engine, closing the parity gap with R; none posted. [MANUAL_RUN_LOG.md](../publisher/chart_a_day/MANUAL_RUN_LOG.md)

## Publisher

The chatbot and the manual content workflow. [publisher/README.md](../publisher/README.md)

- **2026-05** Chatbot QA tuning, three loops (before the move into the monorepo). [QA_TUNING_LOG.md](../publisher/qa/QA_TUNING_LOG.md)
- **2026-07** Chatbot built and working locally: orchestrator, intent parser, query pipeline, validator, executor, chart selector, response assembler.
- **2026-07** Vacancy rates content (four insights) and housing data stories 01–04 drafted, with scope locks and a posting plan; not published. [vacancy_rates/TASKS.md](../publisher/content/vacancy_rates/TASKS.md), [housing/](../publisher/content/housing/)
- **2026-09** Moved into the monorepo. [MIGRATION.md](../publisher/archive/2026-09_monorepo_migration/MIGRATION.md) (archived)
- **2026-10** Publishing strategy merged from the notes vault. [strategy/PUBLISHING.md](strategy/PUBLISHING.md)

## Area Explorer

[AREA_EXPLORER_ROADMAP.md](../area-explorer/AREA_EXPLORER_ROADMAP.md)

- **2026-07** Phase 1 internal CBSA app built: shared query layer, catalog loader, map and chart components, Intelligence frames from `mart_intelligence`. Not yet verified end to end (pip-58).

## Stoop

[stoop/README.md](../stoop/README.md). Parked 2026-12-14 ([decision](decisions/2026-12_park-stoop.md)).

- **2026-06** Stoop Explore v1 live for NYC: curated POI taxonomy and batch pipeline, canonical merge model, public POIs in the frontend, neighborhood explorer review, NTA features, QA coverage panels, bars coverage expansion, launch readiness. [workstreams.md](../stoop/docs/planning/workstreams.md), [current_backlog.md](../stoop/docs/planning/current_backlog.md) (frozen)
- **2026-09** Moved into the monorepo. [MIGRATION.md](../stoop/archive/2026-09_monorepo_migration/MIGRATION.md) (archived)

## Repo and ways of working

- **2026-09** [Documentation approach](decisions/2026-09_documentation-approach.md) decided.
- **2026-10** Documentation overhaul (PR #6): root README, [CONVENTIONS.md](CONVENTIONS.md), [OVERVIEW](OVERVIEW.md), [ARCHITECTURE](ARCHITECTURE.md) and [GLOSSARY](GLOSSARY.md), seven decision records, [STATUS](STATUS.md) and [ROADMAP](ROADMAP.md), `metro-deep-dive/` marked legacy, missing READMEs added. The notes vault was retired.
- **2026-11** Local machine paths removed from tracked files.
- **2026-12** Architecture and work-plan reviews. [review/](review/)
- **2026-12** Backlog.md set up: initiatives as projects, epics as milestones, about 63 tasks and 47 drafts moved from the plans; [AGENTS.md](../AGENTS.md) §5 rewritten. This file and [WORKLOG.md](WORKLOG.md) started.
