# Growth Ranking: Visuals Build Plan

**Status:** Active (Phase 1 approved; Epic 1 next)
**Updated:** 2026-12-02

Outline: vault `rankings_and_analyses/growth/Growth Ranking.md` (status idea, questions K.2, K.6, S6.1). Rules: [VISUALS_BUILD_RULES.md](../../../VISUALS_BUILD_RULES.md). Notebooks: `GROWTH_EXPLORATION.py` and `GROWTH_VISUALS.py`, not started.

## Handoff: where things stand

The outline has a title question, data notes and no findings yet. This plan turns it into five question sets with candidate views and the queries behind them. The Phase 0 probe (below) confirms the growth numbers are ready for all 27 NY CBSAs, and finds three things the outline doesn't know: no NY metro grew faster than the national median metro, the Intelligence peer marts cover only 14 of the 27 NY CBSAs (Elmira is missing), and every peer frame includes a growth or migration input. Dan answered the open decisions on 2026-12-02 (see Locked decisions). The work is now split into the epics under Tasks. Epic 1 (the K.2 ranking) and Epic 4 (the foundations ingest) can start in parallel. **Waiting on Dan:** open decision 8 (the ACS 2021 to 2025 release).

## Title question

Which metros grew over the past decade, and which are beating or trailing places like them?

## Definitions used throughout

| Term | Definition | Source |
|---|---|---|
| Growth | Population change, ACS 5 year 2010 to 2014 pooled (`year = 2014`) against 2020 to 2024 pooled (`year = 2024`). "Over the past decade", midpoints about 2012 and 2022 | D5, `gold.population_demographics` |
| NY CBSAs | The 27 CBSAs with a county in New York, 2023 delineations: 13 metros, 14 micros | D4, `silver.xwalk_cbsa_county` |
| CBSA population | Full CBSA, including out of state counties. New York-Newark-Jersey City is NY, NJ and PA | D3, decision 1 |
| Downstate, Rest of State | Same county seed as the Series Intro, `foundations/etl/reference/ny_county_regions.csv` | Series Intro |
| National comparison | All US metros with both vintages (388 metros; some newer CBSAs lack a 2014 row) | Probe |
| About flat | A change under 1% either way, unless an MOE shows it is real | Decision 5 |

## Findings (Phase 0 probe, 2026-12-02)

Probe run against the warehouse in `.venv-marimo`. These are draft numbers for the plan, not reads.

1. **Data holds.** All 27 NY CBSAs have 2014 and 2024 rows. Published CBSA totals match a county rollup on 2023 delineations exactly, so 2023 boundaries are applied to both vintages.
2. **New York's metros all trail the national median.** The median US metro grew 5.3% (all metros together, 7.7%). The fastest NY metro, Kiryas Joel-Poughkeepsie-Newburgh, grew 4.9%, about the 48th percentile. Albany and New York City are near the 40th, Rochester the 21st, Elmira the 2nd. NY State grew 1.3% against 6.6% for the US.
3. **The ranking splits at zero.** Six metros grew (Poughkeepsie 4.9%, Albany 3.5%, New York 3.5%, Buffalo 2.3%, Ithaca 1.3%, Kingston 0.6%), Rochester was flat (0.1%), and six shrank, down to Elmira at -7.4%. Only one micro grew: Monticello, 3.7%. Twelve of 14 micros lost 2% or more.
4. **New York City's rate depends on the boundary.** Full CBSA: 3.5%. NY counties only: 2.0%. The New Jersey side grew faster. The ranking uses the full CBSA (decision 1).
5. **Buffalo grew.** 2.3%, ahead of Rochester and Syracuse. Worth a check against the Second City thread in Albany Part 1.
6. **Peers change the story.** Against their cross frame top 10 peers, Poughkeepsie (+4.3 points) and Buffalo (+2.1) beat their peers; Albany and New York City match theirs; Syracuse, Watertown and Kingston trail by 3 to 4 points. With character frame peers, Watertown trails by 9.5 points, because its peers are other military towns that grew.
7. **Peer coverage gap.** `mart_intelligence` holds 396 CBSAs. Only 14 NY CBSAs are in it: 12 metros (all but Elmira) plus Jamestown-Dunkirk and Massena-Ogdensburg. Elmira and 12 micros have no frame peers. The size and region group covers Elmira.
8. **Peer circularity.** The opportunity frame (so cross frame peers) uses a `population_growth` topic score and `irs_net_agi`. The character frame uses `irs_net_migration_rate`, `pct_moved_abroad` and `pct_moved_diff_st`. Peers are partly matched on the thing K.6 compares, which pulls gaps toward zero. `irs_net_*` also carries the N11 undercount.
9. **Immigration holds up the totals in the middle of the list.** Native born population fell in Kingston, Glens Falls, Binghamton, Syracuse, Utica-Rome and Watertown while the foreign born population rose. In New York City, foreign born growth (+378k) exceeded native born growth (+284k). Rochester's foreign born population fell slightly. Caveat: native born change includes births, so it is not domestic migration.
10. **No components of change in the warehouse.** No Census PEP table (births, deaths, domestic and international migration). The IRS county totals extract covers domestic moves for 2018 to 2022 only, and lives outside the warehouse at `metro_deep_dives/albany/data/irs_county_totals_2018_2022.csv` (tracked, with its build script beside it). It was Albany's workaround for N11; the warehouse fix was never scheduled. Epic 4 brings PEP and the IRS totals into foundations.
11. **No margins of error anywhere in the warehouse.** `foundations/etl/R/acs_drop_moe.R` strips every `_M` column at ingest. Small micro changes (Amsterdam -0.8%, about 400 people) default to "about flat". Epic 4 can pull B01003 MOEs to test them.
12. **Two method notes for the text.** The Series Intro measured 2008 to 2012 against 2020 to 2024 (NY 2.3% then, 1.3% now; Rest of State 0.0%). And 2020 to 2024 is controlled to 2020 Census based estimates while 2010 to 2014 is controlled to 2010 based ones, the same consistency break the Series Intro footnoted.
13. **ACS 1 year coverage.** `acs_ingest.R` already takes `survey = "acs1"`. 1 year estimates exist only for areas of 65,000 or more, so seven NY micros (Amsterdam, Batavia, Cortland, Gloversville, Hudson, Oneonta, Seneca Falls) have none, and there is no standard 2020 release. PEP already gives annual population for every county, so ACS 1 year earns its place mainly through annual nativity and the newest year (2025 1 year, if released).

## Question sets

Each set lists the question, candidate views and data, and status. Reads are added in Phase 2. Exhibit candidates name the Exhibit Bank type they would use; the final pick happens at the Phase 2 gate.

### QS1. Which NY metros and micros grew, and how fast? (K.2, S6.1)

The core ranking. Answers the title question's first half and supplies the article's one sentence answer.

| View | Form | Data | Angle it adds |
|---|---|---|---|
| 1a. Ranking table | Table | 27 CBSAs: type, 2014 and 2024 population, change, % change, rank among NY metros, US metro percentile, about flat flag | The check table and the reference for every other view |
| 1b. Ranked dot plot, metros solid, micros lighter (D2), reference lines for NY State, Downstate, Rest of State and the US metro median | Dot plot or bar | `growth_cbsa.sql`, `growth_benchmarks.sql` | The ranking at a glance, with zero and the national median visible |
| 1c. Absolute change | Bar | Same | Percent vs people: New York City adds about 660k, more than every other NY CBSA together |
| 1d. Slopegraph, 2014 to 2024, metros only | X.26 | Same | Rank shift; may say little since few ranks move |
| 1e. US metro strip: all 388 metros' growth with NY metros marked | Strip or beeswarm | `growth_national_cbsa.sql` | Finding 2: no NY metro clears the national median |
| 1f. Annual population, metros, 2010 to 2024 (after Epic 4) | Line, indexed | PEP annual, ACS 1 year | Whether the decade's change is steady, front loaded or a post 2020 turn |

Exhibit candidate: 1b, with 1e folded in as the national median line (R6).
Status: planned.

### QS2. Where in the state is growth happening? (S6.1)

The geography under the ranking: Hudson Valley and the Capital District against the Southern Tier and North Country.

| View | Form | Data | Angle it adds |
|---|---|---|---|
| 2a. County growth map, diverging at zero | X.23 | `growth_county.sql`, 62 counties | "Areas", not only CBSAs; covers non CBSA counties |
| 2b. CBSA growth map | X.23 | `growth_cbsa.sql` with `ny_cbsas.sql` geometry | Matches the ranking's unit; weaker since CBSAs leave gaps |
| 2c. Downstate vs Rest of State table, with NYC counties split out | Table | `growth_benchmarks.sql` | Ties back to the Series Intro split |

Tract maps are out: 2010 to 2014 uses 2010 tracts, so tract change needs a crosswalk (the Q3 tract vintage gate).
Exhibit candidate: 2a. One statewide map (the Series Intro already has three).
Status: planned.

### QS3. Which are beating or trailing places like them? (K.6)

The title question's second half and the outline's "second column". All three peer definitions are explored (decision 2):

- **(a) Cross frame peers:** top 10 from `intelligence_cross_frame`. 14 NY CBSAs. Matched partly on growth.
- **(b) Character frame peers:** top 10 from `intelligence_character`. 14 NY CBSAs. Matched on migration, not growth.
- **(c) Size and region group:** US CBSAs of the same type and size band in the same Census region. Covers every metro, Elmira included.

Micros get no peer comparison; one caveat line covers it.

| View | Form | Data | Angle it adds |
|---|---|---|---|
| 3a. Gap table: own growth, comparison median, gap, group size, one block per definition | Table | `growth_peer_gap.sql` | Check table for K.6 |
| 3b. Dumbbell: own growth vs comparison median, sorted by gap | Dumbbell | Same | The K.6 answer in one picture |
| 3c. Scatter: own growth (x) vs comparison median (y), 45 degree line | X.25 | Same | Shows "everyone around here is slow" separately from "this place is slow" |
| 3d. Gap agreement: which gaps keep their sign under all three definitions | Table | Same | Robustness: only gaps that survive every definition go in the text |
| 3e. Who the peers are, for two or three metros worth a sentence (Watertown, Buffalo, Poughkeepsie) | Table | `analyses/position/peers/queries/peer_list.sql` | Makes "places like them" concrete; reuses the Albany peer table form (e4) |

Exhibit candidate: 3b, possibly as a second column beside 1b in one exhibit (outline note "K.6 as the second column"). Which definition prints is picked at the Epic 2 gate.
Status: planned. Gate: peer lists and cluster names are cleared for print; the N11 effect on peers is unchecked (finding 8).

### QS4. What is driving the change? (S6.1, the Series Intro's open thread)

"Immigration holding up the totals." Uses PEP components from Epic 4.

| View | Form | Data | Angle it adds |
|---|---|---|---|
| 4a. Native born vs foreign born change by CBSA | Diverging stacked bar | `growth_nativity.sql` (ACS, ready) | Finding 9. Caveat: native change includes births |
| 4b. Components of change by CBSA: natural increase, domestic migration, international migration, July 2012 to July 2022 | Stacked bar, or X.28 form | PEP county components rolled to CBSA (Epic 4) | The real answer to "what holds up the totals" |
| 4c. Components by year, NY State and a few metros | Line or stacked area | PEP annual | Whether international migration's role changed after 2020 |
| 4d. Domestic migration, 2018 to 2022, IRS county totals | Bar | IRS totals (Epic 4) | Second source for the domestic leg; cross check on PEP |
| 4e. Statewide version: NYC, rest of Downstate, Rest of State | Small table | Same | One line for the text |

Exhibit candidate: 4b.
Status: planned, waiting on Epic 4. R34: PEP and ACS totals won't match. The text uses ACS for the ranking and PEP for shares of change, and says so.

### QS5. Methods and context

Not a section, but the methods note and the check table need these.

| Item | Data | Use |
|---|---|---|
| 5a. Series Intro window vs D5 window, NY State and Rest of State | `growth_benchmarks.sql` with `__YEAR_A__` = 2012 and 2014 | One sentence in the methods note (decision 6) |
| 5b. Significance of small changes | B01003 MOEs from Epic 4 if pulled; otherwise the about flat rule | Which micros print as "about flat" |
| 5c. 2020 Census control break | Text | Footnote, as in the Series Intro |
| 5d. NYC full CBSA vs NY only | `growth_cbsa.sql` | Footnote |
| 5e. PEP vs ACS change, by CBSA | Epic 4 tables | Methods note on why two sources appear |

Status: planned.

## Planned queries

New queries go in this folder's `sql/` with `__NAME__` placeholders (R8). Nothing is copied from analyses.

| File | Returns | Used by |
|---|---|---|
| `sql/growth_cbsa.sql` | 27 NY CBSAs: type, full and NY only population at `__YEAR_A__` and `__YEAR_B__`, change, % change | QS1, QS2, QS5 |
| `sql/growth_benchmarks.sql` | NY State, Downstate, Rest of State, NYC (5 counties), US at both years. Seed path and Downstate column as parameters, like `primer/series_intro/sql/benchmark_stack_up.sql` | QS1, QS2, QS5 |
| `sql/growth_county.sql` | 62 NY counties, both years, with region and CBSA | QS2 |
| `sql/growth_national_cbsa.sql` | All US CBSAs with both years: type, Census region, size band, growth, national percentile | QS1 (1e), QS3 (c) |
| `sql/growth_peer_gap.sql` | Per NY CBSA and peer definition: own growth, comparison median, gap, group size. Reads the peer marts directly in the long form `peer_list.sql` uses | QS3 |
| `sql/growth_nativity.sql` | Native and foreign born change by NY CBSA and benchmark geography | QS4 |
| `sql/growth_components.sql` | PEP components rolled to CBSA over `__START__` to `__END__` | QS4, 1f |
| `sql/growth_annual.sql` | Annual population, PEP and ACS 1 year, NY metros and benchmarks | 1f, 4c |

Reused as is: `analyses/position/peers/queries/peer_list.sql` (3e), `primer/series_intro/sql/ny_cbsas.sql` and `ny_counties.sql` (map geometry, read in place).

## Planned exhibits (provisional)

Filled in for real at the Phase 2 gates. This is the likely shape, sized for a lighter piece (E16).

| # | Exhibit | QS | Draft claim (title) | Form | Exhibit Bank | Status |
|---|---|---|---|---|---|---|
| e1 | Growth ranking | QS1, QS3 | "Half of New York's metros shrank, and none beat the national median" | Ranked dots, peer gap as second column | New (ranked dot, maybe X.32 nutshell family); X.26 if slopegraph wins | Planned |
| e2 | County growth map | QS2 | "Growth runs up the Hudson; the Southern Tier and North Country emptied out" | Diverging choropleth | X.23 | Planned |
| e3 | Against their peers | QS3 | "Buffalo and Poughkeepsie beat places like them; Syracuse and Watertown didn't" | Dumbbell or scatter | New, or X.25 | Planned (may merge into e1) |
| e4 | What holds up the totals | QS4 | "Immigrants kept the middle of the list from shrinking" | Stacked components bar | New, or X.28 | Planned |

Claims are from the probe and will change with the reads.

## Locked decisions

| Decision | Choice | Who, date |
|---|---|---|
| Growth window | ACS 5 year, 2010 to 2014 vs 2020 to 2024 (but see open decision 8) | Dan, 2026-11-02 (D5) |
| Delineations | 2023 CBSAs for both vintages | D4 |
| Metros lead, micros lighter | Yes | D2 |
| Folder | `rankings_and_analyses/growth/`, mirroring the vault | Dan, 2026-12-02 |
| 1. NYC boundary | Full CBSA in the ranking; NY only rate in a footnote | Dan, 2026-12-02 |
| 2. Peer group | Explore all three (cross frame, character, size and region) | Dan, 2026-12-02 |
| 3. Micros in K.6 | No peer comparison for micros; one caveat line | Dan, 2026-12-02 |
| 4. Components source | Pull Census PEP, plus ACS 1 year, through foundations (Epic 4) | Dan, 2026-12-02 |
| 5. Small changes | Look for MOEs; default to "about flat" under 1% | Dan, 2026-12-02 |
| 6. Series Intro window | One sentence in the methods note; no revision to the published piece | Dan, 2026-12-02 |
| 7. IRS county totals | Into the warehouse through foundations (Epic 4, step 4c), which is the staging half of N11 | Proposed 2026-12-02, confirm |

## Open decisions

- [ ] **7. Confirm IRS totals in Epic 4.** Staging the IRS "Total Migration" rows as a county table is the first half of N11. The second half (rebuilding `irs_net_*` from them and rerunning the frames and peers) is bigger and stays out of this piece. *Recommendation:* do the staging half here, since QS4 uses it, and leave the frame rerun on the foundations roadmap.
- [ ] **8. ACS 2021 to 2025 5 year release.** Census usually publishes the next 5 year release in early to mid December, which may be days away. Options: (a) keep D5 as is (2010 to 2014 vs 2020 to 2024); (b) roll both ends forward a year (2011 to 2015 vs 2021 to 2025) if it lands before the Epic 6 build. *Recommendation:* (a) for exploration now, decide at the Epic 6 gate. The queries take the years as parameters, so switching costs a rerun.
- [ ] **9. PEP vintage and window.** The latest county vintage (V2025 if published, else V2024) for 2020 on, and V2020 for 2010 to 2020. Sum the components July 2012 to July 2022 to match the ACS midpoints, with the April to July 2020 seam noted. *Recommendation:* as stated; confirm in Epic 4's data review.
- [ ] **10. ACS 1 year scope.** Tables B01003 (population) and B05002 (nativity), CBSA and county, 2010 to 2025, skipping 2020. *Recommendation:* as stated, after PEP lands. Drop it if 1f and 4c work from PEP alone.

## Print gates

| Gate | Applies | State |
|---|---|---|
| Peer lists and cluster names | QS3 (a) and (b) | Cleared for print |
| Cluster labels ("Type 2: ...") | Only if a cluster label prints | Confirm first |
| N11 IRS undercount | QS3 peers (via `irs_net_*` inputs). QS4 uses the IRS totals, not the warehouse nets | Don't print warehouse net migration; peer effect unchecked |
| New external data (PEP, ACS 1 year, IRS totals) | QS1 (1f), QS4 | Data review in Epic 4 before any drawing (R14) |
| Frame composite scores | None planned | Open decision 15, not used |

## Tasks

The work runs as seven epics. Each ends at a gate where Dan checks the output before the next epic that depends on it starts. Epics 1 to 3 follow the rules' one question set at a time loop; Epic 4 is foundations work and can run beside them.

```
Epic 1 (QS1) ──> Epic 2 (QS3) ──> Epic 3 (QS2) ──┐
                                                  ├──> Epic 6 (build) ──> Epic 7 (review, finalize)
Epic 4 (foundations ingest) ──> Epic 5 (QS4) ─────┘
```

| Epic | Scope | Gate (what Dan checks) | Status |
|---|---|---|---|
| 1 | Exploration setup and the K.2 ranking (QS1, QS5) | Ranking table and reads | Next |
| 2 | Peers (QS3), all three definitions | Gap tables, which definition prints, reads | Not started |
| 3 | Geography (QS2) | County map and reads | Not started |
| 4 | Foundations ingest: PEP, IRS county totals, ACS 1 year, MOEs | Data review after staging; checks after Gold | Not started, can start now |
| 5 | Components of change (QS4, plus 1f) | Component views and reads | Waits on Epic 4 |
| 6 | Exhibit selection and print build | Each exhibit draft | Waits on 1, 2, 3, 5 |
| 7 | Review rounds, finals, handoff | Sign off | Waits on 6 |

### Epic 1: Exploration setup and the K.2 ranking

- [ ] `sql/growth_cbsa.sql`, `sql/growth_benchmarks.sql`, `sql/growth_national_cbsa.sql`
- [ ] `GROWTH_EXPLORATION.py` skeleton: setup, connection, helpers, QS1 section
- [ ] Check table: 27 CBSAs present (13 metros, 14 micros), published totals match the county rollup, NY State and US rates match the probe
- [ ] Views 1a to 1e, with the about flat flag
- [ ] 5a window comparison and 5d NYC footnote numbers
- [ ] Reads for QS1, dated, in the notebook and the Question sets section above
- [ ] **Gate:** Dan reviews the ranking and reads

### Epic 2: Peers (K.6)

- [ ] Define the size and region group: size bands and region rule, written in the notebook (the threshold is stated in the text, R15)
- [ ] `sql/growth_peer_gap.sql`, one block per definition
- [ ] Views 3a to 3e
- [ ] Gap agreement across the three definitions; flag gaps that flip sign
- [ ] Reads for QS3
- [ ] **Gate:** Dan picks the definition that prints and confirms the reads

### Epic 3: Geography

- [ ] `sql/growth_county.sql`
- [ ] Views 2a to 2c (quick maps, house colors, no print polish)
- [ ] Reads for QS2
- [ ] **Gate:** Dan reviews the map and reads

### Epic 4: Foundations ingest (PEP, IRS totals, ACS 1 year)

National tables in the warehouse, not files in this folder, so later pieces (Where New Yorkers Go, Growing Toward Harm?) can use them. Follows the foundations rules: one layer at a time (stage, inspect, then Silver, then Gold), sequential DuckDB writes, a `pipeline_manifest.yml` entry and a data dictionary page per source. The notes below are the scope; a foundations spec (`foundations/etl/PEP_COMPONENTS_SPEC.md` or similar) holds the detail once Dan approves the scope.

**4a. Scope and spec**
- [ ] Confirm the files: Census PEP county `alldata` for V2020 (2010 to 2020) and the latest vintage (2020 on); check whether V2025 is published
- [ ] Write the foundations spec: tables, grain (county by year by component), keys, how the 2020 seam is handled, checks
- [ ] Add the epic to `foundations/ROADMAP.md`
- [ ] **Gate:** Dan approves the spec

**4b. PEP components**
- [ ] `foundations/etl/staging/get_pep_components.R`: download, keep population, births, deaths, natural increase, international, domestic, net migration and residual by county and year
- [ ] Stage, then inspect: county count per year, Connecticut planning regions after 2020, NY State totals against the Census state file
- [ ] **Data review gate (R14):** Dan reviews the staging check output
- [ ] Silver (long, keyed by county GEOID and year) and a Gold or mart rollup to 2023 CBSAs
- [ ] Checks: components sum to population change within the residual; CBSA rollup matches county sums

**4c. IRS county totals (first half of N11)**
- [ ] Finish the "Total Migration" parsing in `get_irs_migration.R`: US, same state and different state rows per county and year
- [ ] Stage, then Silver; check that NY counties match `irs_county_totals_2018_2022.csv`
- [ ] Point QS4 at the warehouse table, and note in N11 that the staging half is done; the Albany extract stays for the published piece
- [ ] **Gate:** Dan reviews the reconciliation

**4d. ACS 1 year and MOEs**
- [ ] `acs_ingest.R` with `survey = "acs1"`: B01003 and B05002, CBSA and county, 2010 to 2025 (no 2020)
- [ ] B01003 MOEs for CBSAs and counties at 2014 and 2024 (5 year), kept in a small separate table since `acs_drop_moe.R` strips them from the main pipeline
- [ ] Checks: CBSA and county counts per year (65,000 threshold), 1 year vs 5 year on the overlap
- [ ] **Gate:** Dan reviews

### Epic 5: Components of change

- [ ] `sql/growth_components.sql`, `sql/growth_annual.sql`, `sql/growth_nativity.sql`
- [ ] Views 4a to 4e and 1f
- [ ] 5e: PEP vs ACS change by CBSA; 5b significance with MOEs
- [ ] Reads for QS4
- [ ] **Gate:** Dan reviews the reads

### Epic 6: Exhibit selection and build

- [ ] Phase 2 gate: Dan picks the view for each claim; fill the exhibit table; settle open decision 8
- [ ] `GROWTH_VISUALS.py`; promote queries (move, don't copy)
- [ ] One exhibit at a time: data cell with asserts, settings cell, draw cell, `marimo check`, headless run, look at the PNG
- [ ] **Gate:** Dan reviews each draft

### Epic 7: Review rounds, finals and handoff

- [ ] Dated review sections; v2 cells beside v1
- [ ] Finals (`draft=False`) for approved exhibits only
- [ ] Article edits checklist for Dan (R27), including the methods note (5a, 5c, 5d, 5e)
- [ ] Update the question bank (K.2, K.6, S6.1) and exhibit bank in the same change
- [ ] At publish: fill the vault `repo` property; copy final PNGs to the vault `images/`
