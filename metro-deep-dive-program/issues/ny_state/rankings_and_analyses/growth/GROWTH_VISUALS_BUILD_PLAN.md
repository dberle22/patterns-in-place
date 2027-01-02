# Growth Ranking: Visuals Build Plan

**Status:** Done
**Updated:** 2027-01-02

Article: vault `rankings_and_analyses/growth/Growth Ranking.md` (questions K.2, K.6, S6.1), with its outline in `drafts/Growth Ranking - Outline.md`. Rules: [VISUALS_BUILD_RULES.md](../../../VISUALS_BUILD_RULES.md). Notebooks: `GROWTH_EXPLORATION.py` and `GROWTH_VISUALS.py`. Published: [Which New York Metros Are Growing?](https://danberle.substack.com/p/which-new-york-metros-are-growing) (2027-01-02).

## Handoff: where things stand

**Published 2027-01-02.** The four growth exhibits in the article are final in [output/](output/) (PNG and SVG). The peer comparison (e3, K.6) was approved as a draft and left out of the article, so it stays in [output/drafts/](output/drafts/) for a later piece. See [the article review](#review-2026-12-31-to-2027-01-02) for what changed. The rest of this section is the original Phase 1 handoff.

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
| About flat | An absolute change under 1%, using unrounded estimates | Decision 5 |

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
| 1f. Annual population, 13 metros, 2010 to 2025 | Line, indexed to July 2010 | `growth_annual.sql`, with the two July 2020 estimates shown separately | Shows the trend within each vintage and the size of the July 2020 revision |

Exhibit candidate: 1b, with 1e folded in as the national median line (R6).
Status: planned.

#### QS1 reads · 2026-12-24 · PIP-1 review

- Five NY metros gained at least 1%, five lost at least 1%, and three were about flat: Kingston (+0.55%), Rochester (+0.11%) and Syracuse (−0.88%). The under-1% flag uses unrounded estimates and is descriptive.
- Kiryas Joel–Poughkeepsie–Newburgh led at +4.90%, ahead of about 47% of the national cohort. All 13 NY metros trailed the +5.28% median of the 388 matched metros, including six in Puerto Rico.
- Monticello was the only micro with a gain (+3.68%). Amsterdam was about flat (−0.85%), and the other 12 micros lost at least 2%.
- The New York metro added 662,281 people versus a net 20,312 across the other 26 NY CBSAs. The population-size order of the 13 metros held at both endpoints.

Verification matched all 27 CBSAs (13 metros and 14 micros) at both endpoints. Each of the 54 warehouse CBSA totals equaled its complete 2023 county rollup. NY State grew 1.3169% and the US grew 6.6269%, which round to the probe’s 1.3% and 6.6%.

**5a.** NY State grew 2.34% in the Series Intro window (2008–12 to 2020–24) and 1.32% in the ranking window (2010–14 to 2020–24). The Rest of State changes were +3,226 (+0.046%) and +853 (+0.012%), respectively.

**5d.** The full New York metro grew 3.46%, from 19,136,256 to 19,798,537. Its 10 NY counties grew 2.04%, from 12,586,065 to 12,843,248. The 2023 crosswalk has 10 NY and 12 NJ counties for this metro. The Pennsylvania reference in the definitions above needs review.

### QS2. Where in the state is growth happening? (S6.1)

The geography under the ranking: Hudson Valley and the Capital District against the Southern Tier and North Country.

| View | Form | Data | Angle it adds |
|---|---|---|---|
| 2a. County growth map, diverging at zero | X.23 | `growth_county.sql` with `ny_counties.sql` geometry | Covers all 62 counties, including 11 outside CBSAs |
| 2b. CBSA growth map | X.23 | `growth_cbsa.sql` with `ny_cbsas.sql` geometry | Matches the ranking's full-CBSA rates. Drawing clips the 2023 delineations to New York. |
| 2c. Downstate vs Rest of State table, with NYC counties split out | Table | `growth_benchmarks.sql` and `growth_county.sql` | Shows the five NYC counties within the NYC subtotal and the NYC subtotal within Downstate |

Tract maps are out: 2010 to 2014 uses 2010 tracts, so tract change needs a crosswalk (the Q3 tract vintage gate).
Both maps are exploration candidates. PIP-6 will select at most one statewide map.
Status: Dan approved the PIP-3 exploration on 2026-12-28.

#### QS2 reads · 2026-12-28 · PIP-3 review

- Mid-Hudson grew 4.16%, with Orange up 8.57% and Rockland up 7.45%. The Capital Region grew 2.56%, led by Saratoga at 7.09%.
- Seven of eight Southern Tier counties and six of seven North Country counties lost population. Tompkins (+1.32%) and Hamilton (+6.40%) were the exceptions in their regions.
- The CBSA map leaves out 11 counties, including Hamilton and Franklin (−9.34%). The Albany CBSA grew 3.48% overall, with Saratoga up 7.09% and Schoharie down 6.54%.
- Downstate gained 257,183 people (+2.04%), accounting for 99.7% of the statewide gain. NYC added 128,955 (+1.54%) within that total, the rest of Downstate added 128,228 (+3.03%), and the Rest of State added 853 (+0.01%).

Verification covered 62 unique counties and all 124 county population observations. All 62 county and 27 CBSA shapes joined and had drawable area. The county sums matched both QS1 endpoints for New York State, Downstate, the Rest of State and NYC. Both maps share a diverging scale centered at zero.

#### QS2 review · 2026-12-28

Dan highlighted that virtually all statewide net growth came from the New York side of the New York metro. The Downstate seed matches its 10 New York counties exactly. They added 257,183 people, while the other 52 counties added 853 in total. The county map shows growth around the Mid-Hudson Valley and Albany even though the Rest of State was essentially flat. Orange, Saratoga and Albany counties grew, as did Erie County (+3.25%).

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

Exhibit candidate: 3b, possibly as a second column beside 1b in one exhibit (outline note "K.6 as the second column"). Choose the print definition during exhibit selection (PIP-6).
Status: Dan approved the exploration on 2026-12-28. Peer lists and cluster names are cleared for print. The N11 effect on peers remains unchecked (finding 8).

#### QS3 reads · 2026-12-24 · PIP-2 review

- Eight of the 12 metros with all three comparisons trailed each median. None beat all three. Buffalo, Ithaca, New York–Newark–Jersey City, and Kiryas Joel–Poughkeepsie–Newburgh changed sides.
- Poughkeepsie beat the cross-frame and character medians by 4.35 and 4.70 percentage points and trailed its Northeast size-band median by 0.91 points. Buffalo beat the two frame medians by 2.09 and 0.67 points and trailed its size-band median by 1.20 points.
- Watertown trailed all three medians, with gaps from 3.94 points against its Northeast size band to 9.48 against its character peers. Elmira had only the size-and-region comparison and trailed its 19-peer median by 8.07 points.

The size-and-region cohorts use other metros in the same Census region and 2010–14 ACS baseline population band (under 250,000, 250,000–499,999, 500,000–999,999, or 1,000,000 or more). Groups range from five to 19. Both frame lists cover 12 NY metros. The medians use nine or ten of the assigned cross-frame peers and seven to ten assigned character peers with both ACS endpoints. Growth and migration inputs in the frames qualify the comparison, and the N11 effect remains unchecked.

### QS4. What is driving the change? (S6.1, the Series Intro's open thread)

"Immigration holding up the totals." Uses PEP components from Epic 4.

| View | Form | Data | Angle it adds |
|---|---|---|---|
| 4a. Native-born and foreign-born population change by CBSA | Diverging stacked bar | `growth_nativity.sql` (ACS) | Change in population stocks by birthplace |
| 4b. Components of change by CBSA, July 2012 to July 2022 | Diverging stacked bar | `growth_components.sql` (PEP) | Natural increase, domestic and international migration, and the published residual as shares of July 2012 population |
| 4c. Components by year, NY State, New York, Albany and Syracuse | Line | `growth_annual.sql` (PEP) | Annual trends through July 2025, split at the vintage break |
| 4d. Domestic migration in 2018–2022 IRS filings | Bar and comparison table | `growth_irs_domestic.sql` and `growth_annual.sql` | Compare the direction of IRS net exemptions and PEP domestic migration for the same year labels |
| 4e. Statewide version: NYC, rest of Downstate, Rest of State | Small table | `growth_components.sql` (PEP) | Three regions add to New York State, with the July 2020 revision in its own column |

Exhibit candidate: 4b.
Status: Dan approved the PIP-5 exploration on 2026-12-28. ACS supplies the ranking. PEP measures the components and separates the July 2020 stock revision. IRS counts tax exemptions as a proxy for people who moved.

#### QS4 reads · 2026-12-28 · PIP-5 review

- Across the ACS endpoints, 14 of the 27 CBSAs lost native-born residents and gained foreign-born residents. In Kingston, a gain of 1,406 foreign-born residents outweighed a decline of 403 native-born residents.
- PEP estimates positive net international migration in all 27 CBSAs over July 2012–July 2022. The summed components were positive in three. Albany and Monticello had negative balances before adding international migration. In Kiryas Joel–Poughkeepsie–Newburgh, births minus deaths already exceeded the domestic migration loss.
- Statewide, net domestic migration was −1.99 million, net international migration was +690,070, and births minus deaths added 659,426. The components and residual sum to −646,823. Adding the separate July 2020 revision of +785,486 yields an endpoint gain of 138,663.
- New York State’s annual net international migration rose from 28,772 in the year ending July 2021 to 290,637 in the year ending July 2024, then fell to 95,634 in the year ending July 2025. All three estimates are from V2025.
- IRS filings and PEP agree on the direction of domestic migration in 23 of 27 CBSAs when grouped by the same 2018–2022 year labels. The IRS shows net losses in 22 CBSAs and PEP in 24. IRS counts exemptions by destination filing year, and PEP estimates people moving in July-to-July intervals.

Verification covered all 27 CBSAs and four PEP benchmarks, 527 July population stocks, and 465 full-year component balances. The annual components and residual matched published change, and the decade totals plus the July 2020 revision matched the endpoint stock change for each geography. ACS nativity stocks matched both QS1 populations for all 27 CBSAs and five benchmarks. IRS domestic totals covered all five filing years for every CBSA.

#### QS4 review · 2026-12-28

Dan singled out the PEP components chart for exhibit selection and asked how New York compares with other states. The July 2020 change between Census bases raised the estimate in all 13 New York metros and nine of 14 micros. The New York metro was revised up by 931,706 and New York State by 785,486.

A comparison of the 50 state rows in the PEP county releases, using the same July 2012–July 2022 component periods and keeping the July 2020 revision separate, puts New York fourth in net international migration (+690,070) and eighth as a share of July 2012 population (+3.53%). New York had the largest net domestic loss (−1,985,207) and the second largest as a share of its starting population (−10.14%, behind Alaska). International migration offset about 35% of that domestic loss. New Jersey, Connecticut and Massachusetts had positive component balances and negative subtotals before adding international migration. New York’s component balance was negative even after adding international migration.

### QS5. Methods and context

Not a section, but the methods note and the check table need these.

| Item | Data | Use |
|---|---|---|
| 5a. Series Intro window vs D5 window, NY State and Rest of State | `growth_benchmarks.sql` with `__YEAR_A__` = 2012 and 2014 | One sentence in the methods note (decision 6) |
| 5b. Small changes | Absolute change under 1% on unrounded ACS 5-year estimates | Which areas print as "about flat" under the descriptive rule |
| 5c. 2020 Census control break | Text | Footnote, as in the Series Intro |
| 5d. NYC full CBSA vs NY only | `growth_cbsa.sql` | Footnote |
| 5e. PEP vs ACS change, by CBSA | Epic 4 tables | Methods note on why two sources appear |

Views 5b and 5e are implemented for review in PIP-5. Kingston, Rochester, Amsterdam and Syracuse meet the descriptive ACS about-flat rule. Rochester is the only CBSA where the two endpoint comparisons differ in sign (+0.11% ACS, −0.16% PEP).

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
| `sql/growth_annual.sql` | PEP annual population and components, NY metros and benchmarks | 1f, 4c |
| `sql/growth_irs_domestic.sql` | 2018–2022 IRS domestic migration totals and annual net exemptions by NY CBSA and bucket | 4d |

Reused as is: `analyses/position/peers/queries/peer_list.sql` (3e), `primer/series_intro/sql/ny_cbsas.sql` and `ny_counties.sql` (map geometry, read in place).

## Selected exhibits

Dan approved proceeding on 2026-12-28. Build the ranking first, followed by county geography, peer examples and PEP components. Treat the state-to-US trend as a compact opener.

| # | Exhibit | QS | Draft claim (title) | Form | Exhibit Bank | Status |
|---|---|---|---|---|---|---|
| Opener | New York and US population trend | QS1 | "New York’s population grew more slowly than the nation’s" | Compact PEP index line with both July 2020 estimates | Line | Draft approved |
| e1 | Growth ranking | QS1 | "Every New York metro grew more slowly than the national median" | Ranked dots, with national metro, state and regional benchmarks | Ranked dot | Draft approved |
| e2 | County growth map | QS2 | "Growth around Albany and the Mid-Hudson stood out amid widespread losses" | County choropleth with light 2023 CBSA outlines | X.23 | Labeled draft approved |
| e3 | Against their peers | QS3 | "Watertown lagged every peer group. Buffalo’s result depends on the group." | Two compact peer comparisons | Dumbbell | Draft approved |
| e4 | What holds up the totals | QS4 | "International migration softened population losses across New York" | PEP components through July 2025, with the July 2020 revision separate | X.28 family | Draft approved |

### PIP-6 exhibit selection · 2026-12-28

Initial Phase 2 proposal. The selected exhibits above reflect the subsequent editorial feedback.

1. **e1. Ranking and peer comparison.** Start with the ranked dots (1b) and keep the national metro median at 5.28%. Try the size-and-region peer median alongside the ACS rate for each metro. It covers all 13 metros, including Elmira, and uses ACS baseline population and Census region, which avoids the IRS input affected by N11. Eleven metros trail their size-and-region medians, including Buffalo and Kiryas Joel–Poughkeepsie–Newburgh. Both beat their medians under the two frame-based definitions, so the peer column changes the claim from provisional e3. Keep micros visually secondary.
2. **e2. County growth map.** Use 2a for the single statewide map. It shows all 62 counties and brings out changes within metro boundaries and in the 11 counties outside CBSAs. Focus the claim on gains in the Mid-Hudson and Albany areas and widespread losses in the Southern Tier and North Country.
3. **e4. PEP components.** Use 4b as the starting point. Frame the claim around international migration softening losses. It was positive in all 27 CBSAs, and only three had a positive component balance. Keep the July 2020 revision separate from the component bars.

For decision 8, keep the reviewed 2010–14 and 2020–24 ACS endpoints for this build. Census schedules the 2021–25 five-year estimates for January 21, 2027. [Census release schedule](https://www.census.gov/programs-surveys/acs/news/data-releases/2025/release.html)

#### Editorial feedback · 2026-12-28

Dan’s thesis is that New York grew slowly relative to the country, with the gains concentrated in the New York metro and a few other areas. The reviewed ACS endpoints put New York at +1.32% and the US at +6.63%. The New York metro’s 10 New York counties account for 99.7% of the statewide gain. Five metros had clear gains, five had clear losses, and three were about flat under the descriptive 1% rule. Twelve of 14 micros had clear losses. New York lost one House seat after the 2020 Census. Federal funding consequences depend on program formulas, and a cycle of outmigration and service cuts is a hypothesis for the article to distinguish from the measured trends. [2020 apportionment results](https://www2.census.gov/programs-surveys/decennial/2020/data/apportionment/presentation-2020-census-apportionment-results.pdf#page=18) · [Census data in funding formulas](https://www.census.gov/newsroom/blogs/random-samplings/2023/06/federal-funding-distribution.html)

For the ranking, retain the comparable national metro, state and regional baselines. For the county map, try a light overlay of 2023 CBSA boundaries to connect it to the ranking. For peers, Dan prefers one or two concrete markets. A pair of small comparisons could show Watertown trailing all three medians and Buffalo beating both frame medians while trailing its Northeast size group. Eight of the 12 metros with all three comparisons trailed every median. The N11 effect on the frame assignments remains unchecked.

Dan prefers the PEP components view if it includes the latest county data. The original July 2012–July 2022 window approximates the midpoints of the ACS windows. The warehouse already covers July 2025, the latest county PEP release. A read-only comparison through July 2025 preserves the July 2020 revision as a separate stock adjustment and finds positive net international migration in all 27 CBSAs and a positive component balance in four. Statewide from July 2022 to July 2025, net international migration added 597,654, net domestic migration subtracted 434,669, and births minus deaths added 125,599. Poughkeepsie’s largest positive component over July 2012–July 2022 was births minus deaths. International migration became its largest positive component over July 2022–July 2025. [Census PEP release schedule](https://www.census.gov/programs-surveys/popest/about/schedule.html)

Where New Yorkers Go is a separate origin–destination question (S4.4 and S4.5). PEP gives net migration, and IRS county-pair data can describe destinations subject to disclosure coverage. Housing costs and job opportunities are hypotheses for that analysis.

#### e1 print draft · 2026-12-28

The first print draft groups all 13 metros and 14 micros and shows the national metro median, New York State, Downstate and the Rest of State. It shades the descriptive about-flat range. The print and exploration notebooks share the ranking inputs through `growth_common.py`. [e1 draft](output/drafts/e1-growth-ranking.png)

Dan approved the ranking draft on 2026-12-28 and asked to build the next exhibit.

#### e2 print draft · 2026-12-28

The map uses a diverging scale centered at zero for all 62 county rates. Dashed lines show the 27 metro and micro boundaries within New York. Four callouts illustrate gains in Orange and Saratoga and losses in Franklin and Chemung. The print and exploration notebooks share the county and CBSA joins. Both passed strict marimo checks and headless runs, and the PNG was inspected. [e2 draft](output/drafts/e2-county-growth-map.png)

Dan liked the map and asked for simple name tags for the Albany, New York City, Buffalo and Rochester CBSAs. The second draft adds those four tags with city anchors inside the respective metro outlines. [e2 labeled draft](output/drafts/e2-county-growth-map-labeled.png)

Dan approved moving on from the labeled map and asked to build the next charts on 2026-12-28.

#### Remaining print drafts · 2026-12-28

- **e3. Peer comparisons.** Two panels use the same horizontal scale for Watertown and Buffalo. Each panel compares the metro’s ACS growth with three peer medians. Watertown trails all three and Buffalo beats both frame medians while trailing the size-and-region median. The source line carries the IRS input qualification. [e3 draft](output/drafts/e3-peer-comparisons.png)
- **e4. PEP components.** Covers all 27 CBSAs from July 2012 to July 2025 in the ACS ranking order, with a diamond for each net component balance. The July 2020 revision is reported separately. All 31 component and stock reconciliations passed, and four CBSAs had a positive component balance. [e4 draft](output/drafts/e4-pep-components.png)
- **Opener. New York and the US.** The July 2012 to July 2025 PEP trend shows both July 2020 stocks, with the vintages drawn as separate segments. The national series sums the 50 states and the District of Columbia, and the New York state rows match the county sums. Endpoint growth was +2.19% in New York and +8.89% nationally. [Opener draft](output/drafts/opener-ny-us-trend.png)

The two notebooks passed strict marimo checks and full headless runs. Each draft PNG was rendered and inspected before building the next one.

Dan approved these three drafts on 2026-12-28. For final review in PIP-7, consider whether the opener should use Census’s 2010–2020 intercensal totals for the historical population trend. Census recommends those totals for population levels and the Vintage 2020 evaluation estimates for the decade’s demographic components. NYC Planning uses the intercensal totals in its historical tables. The approved drafts show the difference between the two July 2020 estimates explicitly, with the revision separate in the component accounting. [Census user guidance](https://www.census.gov/programs-surveys/popest/guidance.html) · [NYC Planning population report](https://www.nyc.gov/assets/planning/downloads/pdf/our-work/reports/current-population-estimates-march-2025-release.pdf#page=26)

Dan chose to ingest the Census national and state intercensal totals and use them in a revised opener. PIP-98 tracks that work ahead of the PIP-7 final exports.

#### Opener draft 2 · 2026-12-28

The second draft uses the Census workbook's published New York and U.S. totals from July 2012 through the April 1, 2020 Census benchmark. The second segment starts on July 1, 2020 with Vintage 2025 and runs to July 2025. The chart labels the July handoff and gives the April benchmark its own point. Each geography is indexed to its July 2012 intercensal total. The ranking continues to use ACS five-year estimates, and the component exhibit continues to use V2020 and V2025 with the July 2020 revision shown separately. [Intercensal draft](output/drafts/opener-ny-us-trend-intercensal.png) · [Approved draft](output/drafts/opener-ny-us-trend.png)

| Geography | July 2012 intercensal population | July 2025 population | Approved draft | Draft 2 | Difference |
|---|---:|---:|---:|---:|---:|
| New York | 19,758,616 | 20,002,427 | +2.19% | +1.23% | −0.96 pp |
| United States | 314,339,099 | 341,784,857 | +8.89% | +8.73% | −0.16 pp |

Both locked notebooks passed `marimo check --strict` and full headless runs. The new PNG was inspected, and the approved draft PNGs matched their prior checksums. Dan approved the intercensal draft on 2026-12-28 for the PIP-7 final exports.

## Review, 2026-12-31 to 2027-01-02

Dan wrote the article in the vault, with three rounds of review on the text. He approved the charts as drafted, with no v3 cells. The labeled county map and the intercensal opener are the v2 versions, and each sits beside its v1 cell.

**Agreed changes**

- Added a section near the top explaining why the population totals show growth while births, deaths and moves add up to a loss. PEP totals were adjusted to the 2020 Census, and the 2010s components were not.
- Moved Downstate ahead of migration, which keeps the two ACS sections together. This replaces the outline's order.
- Added the Downstate and Rest of State component split below, which answers what kept the rest of the state flat.
- Left out the peer comparison (e3). K.6 is still open for a later piece.
- Kept the chart source lines general so the charts can be reused. Dan chose to publish without Substack captions.

**Regional components, July 2012 to July 2025** (`growth_components.sql`)

| | Downstate | Rest of State | NY State |
|---|---:|---:|---:|
| Net domestic migration | −2,085,676 | −334,200 | −2,419,876 |
| Net international migration | +1,109,138 | +178,586 | +1,287,724 |
| Births minus deaths | +786,402 | −1,377 | +785,025 |
| Residual | −9,296 | −998 | −10,294 |
| Component balance | −199,432 | −157,989 | −357,421 |
| July 2020 revision (separate) | +631,241 | +154,245 | +785,486 |

Most of the July 2020 revision was Downstate. Without it, both regions show a loss, so the finding that nearly all net growth was Downstate depends on the adjusted totals. Keep this in mind when citing the 99.7% share.

Of the 52 Rest of State counties, 15 grew (+113,682 people) and 37 shrank (−112,829), for a net +853.

**Published exhibits, in order**

| Order | File | Final |
|---|---|---|
| 1 | `opener-ny-us-trend-intercensal` | [PNG](output/opener-ny-us-trend-intercensal.png) |
| 2 | `population_rank_history` | Reused from the [Series Intro](../../primer/series_intro/output/drafts/population_rank_history.png) |
| 3 | `e1-growth-ranking` | [PNG](output/e1-growth-ranking.png) |
| 4 | `e2-county-growth-map-labeled` | [PNG](output/e2-county-growth-map-labeled.png) |
| 5 | `e4-pep-components` | [PNG](output/e4-pep-components.png) |

**Article edits checklist (R27)**

Text and typo edits went to Dan in review, and the published text was read against the numbers on 2027-01-02. Methods notes:

- [x] 5a. Series Intro window (+2.34%) against this window (+1.32%): left out of the article. Dan dropped the caption that carried it.
- [x] 5c. 2020 Census break: explained in the article for PEP. The same break in the ACS windows is recorded here only.
- [x] 5d. Full New York metro (+3.46%) against its New York counties (+2.04%): in the ranking chart's source line.
- [x] 5e. Why ACS and PEP both appear: explained near the top of the article.

## Locked decisions

| Decision | Choice | Who, date |
|---|---|---|
| Growth window | ACS five-year 2010–14 vs 2020–24 | Dan, 2026-11-02 (D5) and 2026-12-28 |
| Delineations | 2023 CBSAs for both vintages | D4 |
| Metros lead, micros lighter | Yes | D2 |
| Folder | `rankings_and_analyses/growth/`, mirroring the vault | Dan, 2026-12-02 |
| 1. NYC boundary | Full CBSA in the ranking; NY only rate in a footnote | Dan, 2026-12-02 |
| 2. Peer group | Explore all three (cross frame, character, size and region) | Dan, 2026-12-02 |
| 3. Micros in K.6 | No peer comparison for micros; one caveat line | Dan, 2026-12-02 |
| 4. Components source | Census PEP through foundations (Epic 4) | Dan, 2026-12-02 and 2026-12-27 |
| 5. Small changes | Use the descriptive "about flat" flag for absolute change under 1%. Defer the MOE pull. | Dan, 2026-12-27 |
| 6. Series Intro window | One sentence in the methods note; no revision to the published piece | Dan, 2026-12-02 |
| 7. IRS county totals | Foundations destination years 2012–2024, with the 2022–2023 method change labeled. Use 2018–2022 for QS4 and reconciliation. PIP-9 owns the N11 net-metric rebuild and rerun. | Dan, 2026-12-27 |
| 8. ACS release | Keep the reviewed ACS windows for print. Census schedules the 2021–25 five-year release for January 21, 2027. | Dan, 2026-12-28 |
| 9. PEP vintage and window | V2020 and V2025. Keep July 2012–July 2022 for the midpoint comparison in exploration and use July 2012–July 2025 for print. Keep the July 2020 revision separate. | Dan, 2026-12-24 and 2026-12-28 ([spec](../../../../../foundations/etl/PEP_COMPONENTS_SPEC.md)) |
| 10. ACS scope | PEP for annual population and components. Use existing 5-year ACS population and nativity at the ranking endpoints. Revisit ACS 1-year nativity later. | Dan, 2026-12-27 ([coverage checks](../../../../../foundations/etl/PEP_COMPONENTS_SPEC.md#annual-population-acs-nativity-and-small-changes)) |

## Print gates

| Gate | Applies | State |
|---|---|---|
| Peer lists and cluster names | QS3 (a) and (b) | Cleared for print |
| Cluster labels ("Type 2: ...") | Only if a cluster label prints | Confirm first |
| N11 IRS undercount | QS3 peers (via `irs_net_*` inputs). QS4 uses the IRS totals, not the warehouse nets | Don't print warehouse net migration; peer effect unchecked |
| New external data (PEP and IRS totals) | QS1 (1f), QS4 | PEP staging and IRS reconciliation cleared on 2026-12-27 (R14). |
| Frame composite scores | None planned | Open decision 15, not used |

## Tasks

The work runs as seven epics, tracked in Backlog.md under the milestone **NY: Growth Ranking**. Each epic's checklist is now its task's acceptance criteria (`backlog task view pip-1 --plain`), so this section keeps only the shape of the work. Each epic ends at a gate where Dan checks the output before the next epic that depends on it starts. Epics 1 to 3 follow the rules' one question set at a time loop; Epic 4 is foundations work and can run beside them.

```
Epic 1 (QS1) ──> Epic 2 (QS3) ──> Epic 3 (QS2) ──┐
                                                  ├──> Epic 6 (build) ──> Epic 7 (review, finalize)
Epic 4 (foundations ingest) ──> Epic 5 (QS4) ─────┘
```

| Epic | Task | Scope | Gate (what Dan checks) | Depends on |
|---|---|---|---|---|
| 1 | pip-1 | Exploration setup and the K.2 ranking (QS1, QS5) | Ranking table and reads | |
| 2 | pip-2 | Peers (QS3), all three definitions | Gap tables and reads | pip-1 |
| 3 | pip-3 | Geography (QS2) | County map and reads | pip-2 |
| 4 | pip-4 (subtasks pip-4.1 to pip-4.4) | Foundations ingest: spec, PEP, IRS county totals, and coverage review for use of existing ACS data | Spec approval, data review after staging, checks after Gold | |
| 5 | pip-5 | Components of change (QS4, plus 1f) | Component views and reads | pip-4 |
| 6 | pip-6 | Exhibit selection and print build | Peer definition for print and each exhibit draft | pip-1, pip-2, pip-3, pip-5 |
| 7 | pip-7 | Review rounds, finals, handoff | Sign off | pip-6 |

Status lives on the board, not here: `backlog task list -m "NY: Growth Ranking" --plain`.

### Epic 4 scope note

National tables in the warehouse, not files in this folder, so later pieces (Where New Yorkers Go, Growing Toward Harm?) can use them. Follows the foundations rules: one layer at a time (stage, inspect, then Silver, then Gold), sequential DuckDB writes, a `pipeline_manifest.yml` entry and a data dictionary page per source. The step by step scope is in pip-4.1 to pip-4.4. The [foundations spec](../../../../../foundations/etl/PEP_COMPONENTS_SPEC.md) records the source windows and layer checks.
