import marimo

__generated_with = "0.26.1"
app = marimo.App(width="full")

with app.setup:
    import math
    import sys
    from pathlib import Path

    import altair as alt
    import geopandas as gpd
    import marimo as mo
    import matplotlib.pyplot as plt
    import pandas as pd
    import yaml
    from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm
    from matplotlib.ticker import PercentFormatter

    HERE = Path(__file__).resolve().parent
    ISSUES = HERE.parents[2]
    FOUNDATIONS = ISSUES.parents[1] / "foundations"
    THEME_PATH = FOUNDATIONS / "visual_library" / "chart_engine_py" / "chart_engine" / "pip_theme.yml"
    PALETTE = yaml.safe_load(THEME_PATH.read_text())["palette"]
    METRO_COLOR = PALETTE["highlight"]["selection"]
    COMPARISON_COLOR = PALETTE["neutral"]["comparison_fill"]
    sys.path[:0] = [str(HERE), str(ISSUES / "_shared" / "act_1")]
    from duckdb_helpers import connect_duckdb
    from growth_common import (
        DOWNSTATE, SEED, SQL_DIR, YEAR_A, YEAR_B, drawable_count, load_growth, load_growth_maps, load_peer_gaps,
        load_pep_annual, run_sql, sum_pep_components,
    )

    PEP_START, PEP_END = 2012, 2022
    NYC_CBSA = "35620"
    PEER_LIST_SQL = ISSUES.parent / "analyses" / "position" / "peers" / "queries" / "peer_list.sql"
    PEER_LABELS = {
        "cross_frame": "Cross frame",
        "character": "Character frame",
        "size_region": "Size and region",
    }
    COMPONENT_LABELS = {
        "natural_increase": "Births minus deaths",
        "domestic_migration": "Domestic migration",
        "international_migration": "International migration",
        "residual": "Published residual",
    }
    COMPONENT_COLORS = [
        METRO_COLOR, PALETTE["diverging"]["worse"], PALETTE["diverging"]["better"],
        PALETTE["neutral"]["outline"],
    ]


@app.cell(hide_code=True)
def _():
    mo.md("""
    # New York population growth exploration

    ## QS1. Which metros and micros grew, and how fast?

    Compare ACS five-year estimates for 2010–14 and 2020–24 on fixed 2023
    CBSA boundaries. An area enters the NY ranking if at least one member
    county is in New York. The ranking counts all member counties.
    """)
    return


@app.cell
def _():
    con = connect_duckdb()
    return (con,)


@app.cell
def _(con):
    ny_growth, national, benchmarks, national_metros, metro_median = load_growth(con)
    return benchmarks, metro_median, national, national_metros, ny_growth


@app.cell
def _(benchmarks, metro_median, national_metros, ny_growth):
    _counts = ny_growth["cbsa_type"].value_counts()
    _matched = sum(
        (ny_growth[f"pop_{year}"] == ny_growth[f"county_pop_{year}"])
        & (ny_growth[f"county_count_{year}"] == ny_growth["county_count"])
        for year in ("a", "b")
    )
    _rates = benchmarks.set_index("geography")["growth_rate"]
    checks = pd.DataFrame(
        [
            ("Unique NY CBSAs", ny_growth["cbsa_code"].nunique(), 27),
            ("NY CBSA rows", len(ny_growth), 27),
            ("NY metros", _counts.get("metro", 0), 13),
            ("NY micros", _counts.get("micro", 0), 14),
            ("CBSA-year totals matching complete county rollups", int(_matched.sum()), 54),
            ("National metros with both endpoints", len(national_metros), 388),
            ("National metro median, rounded %", round(100 * metro_median, 1), 5.3),
            ("NY State growth, rounded %", round(100 * _rates["NY State"], 1), 1.3),
            ("US growth, rounded %", round(100 * _rates["US"], 1), 6.6),
        ],
        columns=["Check", "Observed", "Expected"],
    )
    checks["Passed"] = checks["Observed"] == checks["Expected"]
    mo.vstack([mo.md("### Verification against the county rollup and Phase 0"), mo.ui.table(checks)])
    return (checks,)


@app.cell
def _(checks, national_metros, ny_growth):
    assert checks["Passed"].all(), checks.loc[~checks["Passed"]].to_string(index=False)

    # The percentile denominator is the full national metro cohort. Micro rows
    # have no metro rank or percentile. Apply the flat rule before rounding.
    ranking = ny_growth.merge(
        national_metros[["cbsa_code", "national_percentile"]], on="cbsa_code",
        how="left", validate="one_to_one",
    )
    _metro = ranking["cbsa_type"].eq("metro")
    assert ranking.loc[_metro, "national_percentile"].notna().all()
    ranking["ny_metro_rank"] = (
        ranking.loc[_metro, "growth_rate"].rank(ascending=False, method="min").astype("Int64")
    )
    ranking["about_flat"] = ranking["growth_rate"].abs() < 0.01
    return (ranking,)


@app.cell(hide_code=True)
def _(ranking):
    _view = ranking[[
        "cbsa_name", "cbsa_type", "pop_a", "pop_b", "pop_change", "growth_rate",
        "ny_metro_rank", "national_percentile", "about_flat",
    ]]
    mo.vstack([
        mo.md("### 1a. Ranking\n\nAbout flat means an absolute change under 1%. The flag is descriptive."),
        mo.ui.table(
            _view, page_size=27,
            format_mapping={
                "pop_a": "{:,.0f}", "pop_b": "{:,.0f}", "pop_change": "{:+,.0f}",
                "growth_rate": "{:+.2%}", "national_percentile": "{:.1%}",
            },
        ),
    ])
    return


@app.cell
def _(benchmarks, metro_median, ranking):
    _reference = benchmarks.loc[
        benchmarks["geography"].isin(["NY State", "Downstate", "Rest of State"]),
        ["geography", "growth_rate"],
    ]
    _reference = pd.concat([
        _reference, pd.DataFrame({"geography": ["National metro median"], "growth_rate": [metro_median]}),
    ])
    _rules = alt.Chart(_reference).mark_rule(strokeWidth=1.5).encode(
        x="growth_rate:Q",
        strokeDash=alt.StrokeDash("geography:N", title="Benchmarks"),
        tooltip=["geography:N", alt.Tooltip("growth_rate:Q", format="+.2%")],
    )
    _zero = alt.Chart(pd.DataFrame({"zero": [0]})).mark_rule(color="#999999").encode(x="zero:Q")
    _dots = alt.Chart(ranking).mark_circle(size=80).encode(
        x=alt.X("growth_rate:Q", title="Population change (%)", axis=alt.Axis(format="%")),
        y=alt.Y("cbsa_name:N", sort=ranking["cbsa_name"].tolist(), title=None, axis=alt.Axis(labelLimit=280)),
        color=area_color(),
        tooltip=["cbsa_name:N", alt.Tooltip("growth_rate:Q", format="+.2%"), "about_flat:N"],
    )
    dots = (_zero + _rules + _dots).properties(title="1b. Population growth ranking", width=580, height=580)
    mo.ui.altair_chart(dots)
    return (dots,)


@app.cell
def _(ranking):
    people = alt.Chart(ranking).mark_bar().encode(
        x=alt.X("pop_change:Q", title="Population change (people)", axis=alt.Axis(format="~s")),
        y=alt.Y("cbsa_name:N", sort=alt.SortField("pop_change", order="descending"),
                title=None, axis=alt.Axis(labelLimit=280)),
        color=area_color(),
        tooltip=["cbsa_name:N", alt.Tooltip("pop_change:Q", format="+,.0f")],
    ).properties(title="1c. Population gained or lost", width=580, height=580)
    mo.ui.altair_chart(people)
    return (people,)


@app.cell
def _(ranking):
    _metros = ranking.query("cbsa_type == 'metro'")[["cbsa_name", "pop_a", "pop_b"]]
    # Rank metros by population separately at each endpoint to expose any reorderings.
    _long = _metros.rename(columns={"pop_a": YEAR_A, "pop_b": YEAR_B}).melt(
        id_vars="cbsa_name", var_name="year", value_name="population",
    )
    _long["size_rank"] = _long.groupby("year")["population"].rank(ascending=False, method="min")
    _base = alt.Chart(_long).encode(
        x=alt.X("year:O", title="ACS five-year end year"),
        y=alt.Y("size_rank:Q", title="NY metro rank by population", scale=alt.Scale(
            reverse=True, domain=[0.5, 13.5],
        ), axis=alt.Axis(values=list(range(1, 14)))),
        tooltip=["cbsa_name:N", "year:O", "size_rank:Q", alt.Tooltip("population:Q", format=",.0f")],
    )
    _trend = _base.mark_line(point=True, color=METRO_COLOR).encode(detail="cbsa_name:N")
    _labels = _base.mark_text(align="left", dx=8).encode(text="cbsa_name:N").transform_filter(
        alt.datum.year == YEAR_B
    )
    slope = (_trend + _labels).properties(title="1d. New York metro population ranks", width=370, height=320)
    mo.ui.altair_chart(slope)
    return (slope,)


@app.cell
def _(metro_median, national_metros, ranking):
    _metros = national_metros.assign(
        cohort=national_metros["cbsa_code"].isin(ranking["cbsa_code"]).map(
            {True: "NY metro", False: "Other national metro"},
        ),
    )
    _strip = alt.Chart(_metros).mark_tick(thickness=1.6, size=23).encode(
        x=alt.X("growth_rate:Q", title="Population change (%)", axis=alt.Axis(format="%")),
        y=alt.Y("cohort:N", title=None),
        color=alt.Color("cohort:N", legend=None, scale=alt.Scale(
            domain=["NY metro", "Other national metro"], range=[METRO_COLOR, COMPARISON_COLOR],
        )),
        tooltip=["cbsa_name:N", alt.Tooltip("growth_rate:Q", format="+.2%")],
    )
    _median = alt.Chart(pd.DataFrame({"median": [metro_median]})).mark_rule(
        color="#353e44", strokeDash=[5, 3],
    ).encode(x="median:Q", tooltip=[alt.Tooltip("median:Q", title="National median", format=".2%")])
    strip = (_strip + _median).properties(title="1e. Growth across 388 national metros", width=580, height=105)
    mo.ui.altair_chart(strip)
    return (strip,)


@app.cell
def _(pep_annual, ranking, qs4_checks):
    assert qs4_checks["Passed"].all(), qs4_checks.loc[~qs4_checks["Passed"]].to_string(index=False)
    _metros = ranking.query("cbsa_type == 'metro'")[["cbsa_code", "ny_metro_rank"]]
    _stocks = pep_annual.query("geography_type == 'cbsa' and component == 'population'").merge(
        _metros, left_on="geo_id", right_on="cbsa_code", validate="many_to_one",
    )
    # Index both vintages to the same July 2010 stock so the two July 2020
    # values remain distinct. Separate line groups never connect across the seam.
    _baseline = _stocks.loc[_stocks["year"].eq(2010)].set_index("geo_id")["people"]
    _stocks["index"] = 100 * _stocks["people"] / _stocks["geo_id"].map(_baseline)
    _stocks["Metro"] = _stocks["geography"].str.split(",").str[0]
    _stocks["Vintage"] = _stocks["vintage"].map({2020: "V2020", 2025: "V2025"})
    _base = alt.Chart(_stocks).encode(
        x=alt.X("year:Q", title="July 1", scale=alt.Scale(domain=[2010, 2025], zero=False),
                axis=alt.Axis(values=[2010, 2015, 2020, 2025], format="d")),
    )
    _break = _base.transform_filter(alt.datum.year == 2020).transform_aggregate(
        groupby=["year"],
    ).mark_rule(color=PALETTE["neutral"]["outline"], strokeDash=[3, 3])
    _line = _base.mark_line(point=True, color=METRO_COLOR).encode(
        y=alt.Y("index:Q", title="July 2010 = 100", scale=alt.Scale(zero=False)),
        strokeDash=alt.StrokeDash("Vintage:N", scale=alt.Scale(
            domain=["V2020", "V2025"], range=[[1, 0], [4, 2]],
        )),
        tooltip=["Metro:N", "Vintage:N", alt.Tooltip("year:Q", format="d"),
                 alt.Tooltip("people:Q", title="Population", format=",.0f"),
                 alt.Tooltip("index:Q", title="Population index", format=".2f")],
    )
    annual_population = (_break + _line).properties(width=210, height=100).facet(
        facet=alt.Facet(
            "Metro:N", title=None, header=alt.Header(labelLimit=210),
            sort=_stocks.sort_values("ny_metro_rank")["Metro"].unique().tolist(),
        ),
        columns=3,
        title=alt.Title(
            "1f. Annual metro population, indexed",
            subtitle="The vertical rule marks the two estimates for July 2020. Metro boundaries are fixed at 2023.",
        ),
    )
    mo.ui.altair_chart(annual_population)
    return (annual_population,)


@app.cell
def _(benchmarks, con, ranking):
    _intro = run_sql(
        con, SQL_DIR / "growth_benchmarks.sql", year_a=2012, year_b=YEAR_B,
        downstate=DOWNSTATE, seed_path=SEED,
    )
    window_comparison = pd.concat([_intro, benchmarks], ignore_index=True).query(
        "geography in ['NY State', 'Rest of State']"
    )
    _nyc = ranking.set_index("cbsa_code").loc[NYC_CBSA]
    nyc_footnote = pd.DataFrame(
        [
            ("Full NY–NJ metro", _nyc.pop_a, _nyc.pop_b, _nyc.pop_change, _nyc.growth_rate),
            ("NY counties only", _nyc.ny_pop_a, _nyc.ny_pop_b, _nyc.ny_pop_change, _nyc.ny_growth_rate),
        ],
        columns=["Geography", "pop_a", "pop_b", "pop_change", "growth_rate"],
    )
    _formats = {
        "pop_a": "{:,.0f}", "pop_b": "{:,.0f}", "pop_change": "{:+,.0f}", "growth_rate": "{:+.2%}",
    }
    mo.vstack([
        mo.md("### 5a. Series Intro and ranking windows"),
        mo.ui.table(window_comparison, format_mapping=_formats),
        mo.md("### 5d. New York metro boundary footnote"),
        mo.ui.table(nyc_footnote, format_mapping=_formats),
        mo.md(
            "The metro grew 3.46% across all 22 New York and New Jersey counties. "
            "Its 10 New York counties grew 2.04%. The 2023 crosswalk lists NY and NJ."
        ),
    ])
    return nyc_footnote, window_comparison


@app.cell(hide_code=True)
def _():
    mo.md("""
    ### QS1 reads · 2026-12-24 · For Dan’s review

    - Five New York metros gained at least 1%, five lost at least 1%, and three were about
      flat: Kingston (+0.55%), Rochester (+0.11%) and Syracuse (−0.88%).
    - Kiryas Joel–Poughkeepsie–Newburgh led at 4.90%. All 13 NY metros trailed the
      5.28% national metro median. The 388-metro comparison includes six Puerto Rico metros.
    - Monticello was the only micro with a gain (+3.68%). Amsterdam was about flat
      (−0.85%), and the other 12 micros lost at least 2%.
    - The New York metro added 662,281 people, versus a net 20,312 across the other
      26 NY CBSAs. The population-size order of the 13 metros held at both endpoints.
    """)
    return



@app.cell(hide_code=True)
def _():
    mo.md("""
    ## QS2. Where in the state is growth happening?

    Both maps compare ACS 2010–14 with 2020–24. The county view includes
    all 62 New York counties. The CBSA view shows the New York portions of
    2023 CBSAs, colored by the rate for all member counties across state
    lines. Gray marks areas outside a CBSA in that view.
    """)
    return


@app.cell
def _(con, ny_growth):
    cbsa_map_data, county_growth, county_map_data = load_growth_maps(con, ny_growth)
    return cbsa_map_data, county_growth, county_map_data


@app.cell
def _(benchmarks, cbsa_map_data, county_growth, county_map_data):
    _pops = ["pop_a", "pop_b"]
    _benchmark = benchmarks.set_index("geography")
    _downstate = county_growth["downstate"]
    _nyc = county_growth["redc_region"].eq("New York City")
    _county_groups = {
        "NY State": county_growth,
        "Downstate": county_growth.loc[_downstate],
        "Rest of State": county_growth.loc[~_downstate],
        "NYC (five counties)": county_growth.loc[_nyc],
    }
    geo_checks = pd.DataFrame(
        [
            ("NY county rows", len(county_growth), 62),
            ("Unique NY counties", county_growth["county_geoid"].nunique(), 62),
            ("County population observations at both endpoints",
             int(county_growth[_pops].notna().sum().sum()), 124),
            ("Counties with a known Downstate assignment", int(_downstate.notna().sum()), 62),
            ("Downstate counties", int(_downstate.sum()), 10),
            ("NYC counties within Downstate", int((_nyc & _downstate).sum()), 5),
            ("NYC counties", int(_nyc.sum()), 5),
            ("Counties with drawable geometry and growth", drawable_count(county_map_data), 62),
            ("CBSAs with drawable geometry and growth", drawable_count(cbsa_map_data), 27),
            ("Regional endpoint totals matching QS1 benchmarks", sum(
                int(_rows[_pops].sum().eq(_benchmark.loc[_region, _pops]).sum())
                for _region, _rows in _county_groups.items()
            ), 8),
        ],
        columns=["Check", "Observed", "Expected"],
    )
    geo_checks["Passed"] = geo_checks["Observed"] == geo_checks["Expected"]
    mo.vstack([mo.md("### QS2 verification"), mo.ui.table(geo_checks)])
    return (geo_checks,)


@app.cell
def _(benchmarks, county_growth, geo_checks):
    assert geo_checks["Passed"].all(), geo_checks.loc[~geo_checks["Passed"]].to_string(index=False)
    _benchmark = benchmarks.set_index("geography")
    _pops = ["pop_a", "pop_b"]
    _nyc = county_growth.loc[county_growth["redc_region"].eq("New York City")].set_index("county_name")
    _rest_of_downstate = _benchmark.loc["Downstate", _pops] - _benchmark.loc["NYC (five counties)", _pops]
    regional_table = pd.concat([
        _benchmark.loc[["NY State", "Downstate"], _pops],
        _benchmark.loc[["NYC (five counties)"], _pops].rename(
            index={"NYC (five counties)": "Within Downstate · NYC subtotal"},
        ),
        _nyc[_pops].rename(index=lambda name: f"Within NYC · {name}"),
        pd.DataFrame([_rest_of_downstate], index=["Within Downstate · outside NYC"]),
        _benchmark.loc[["Rest of State"], _pops],
    ]).rename_axis("Geography").reset_index()
    regional_table["Change"] = regional_table["pop_b"] - regional_table["pop_a"]
    regional_table["Change (%)"] = regional_table["Change"] / regional_table["pop_a"]
    regional_table = regional_table.rename(columns={"pop_a": "2010–14 ACS", "pop_b": "2020–24 ACS"})
    mo.vstack([
        mo.md(
            "### 2c. Downstate and Rest of State\n\n"
            "Downstate and Rest of State add to New York State. Within Downstate, "
            "the NYC subtotal includes the five county rows. The rest of Downstate "
            "is shown on the row labeled ‘outside NYC’."
        ),
        mo.ui.table(regional_table, page_size=len(regional_table), format_mapping={
            "2010–14 ACS": "{:,.0f}", "2020–24 ACS": "{:,.0f}", "Change": "{:+,.0f}",
            "Change (%)": "{:+.2%}",
        }),
    ])
    return (regional_table,)


@app.cell
def _(cbsa_map_data, county_map_data, geo_checks):
    assert geo_checks["Passed"].all(), geo_checks.loc[~geo_checks["Passed"]].to_string(index=False)
    # Hold geography and color constant so the views show the effect of the unit.
    _max_growth = max(county_map_data["growth_rate"].abs().max(), cbsa_map_data["growth_rate"].abs().max())
    _limit = max(1, math.ceil(100 * _max_growth / 5)) * 0.05
    _norm = TwoSlopeNorm(vmin=-_limit, vcenter=0, vmax=_limit)
    county_growth_map = draw_growth_map(
        county_map_data, county_map_data, _norm, "2a. Population change by county",
        "62 New York counties",
    )
    cbsa_growth_map = draw_growth_map(
        cbsa_map_data, county_map_data, _norm, "2b. Population change by CBSA",
        "Full-CBSA rates · New York portions shown · Gray = outside CBSAs",
    )
    mo.hstack([mo.as_html(county_growth_map), mo.as_html(cbsa_growth_map)], wrap=True)
    return cbsa_growth_map, county_growth_map


@app.cell(hide_code=True)
def _():
    mo.md("""
    ### QS2 reads · 2026-12-28 · For Dan’s review

    - Mid-Hudson grew 4.16%, with Orange up 8.57% and Rockland up 7.45%.
      The Capital Region grew 2.56%, led by Saratoga at 7.09%.
    - Seven of eight Southern Tier counties and six of seven North Country counties lost
      population. Tompkins (+1.32%) and Hamilton (+6.40%) were the exceptions in their regions.
    - The CBSA map leaves out 11 counties, including Hamilton and Franklin (−9.34%).
      The Albany CBSA grew 3.48% overall, with Saratoga up 7.09% and Schoharie down 6.54%.
    - Downstate gained 257,183 people (+2.04%), accounting for 99.7% of the statewide gain.
      NYC added 128,955 (+1.54%) within that total, the rest of Downstate added
      128,228 (+3.03%), and the Rest of State added 853 (+0.01%).
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md("""
    ## QS3. Which metros beat or trail places like them?

    Compare each metro’s ACS population change with three unweighted medians.
    The cross-frame and character-frame medians use each mart’s assigned top ten
    peers with both ACS endpoints. The group size shows how many contributed.
    Micros can appear in an assigned list. Only New York metros receive comparisons.

    The size-and-region group uses other metros in the same Census region and
    2010–14 ACS baseline population band: under 250,000, 250,000–499,999,
    500,000–999,999, or 1,000,000 or more. The warehouse geography dimension
    supplies the region. Each group excludes the metro being compared.

    Cross-frame peers are matched partly on growth and migration inputs.
    Character-frame peers are matched partly on migration inputs. The IRS inputs
    carry the N11 undercount, and its effect on these peer lists remains untested.
    """)
    return


@app.cell
def _(con, national, ranking):
    peer_gaps = load_peer_gaps(con, national)
    peer_gaps["Comparison"] = peer_gaps["definition"].map(PEER_LABELS)
    _expected_metros = set(ranking.loc[ranking["cbsa_type"].eq("metro"), "cbsa_code"])
    _coverage = peer_gaps.loc[peer_gaps["group_size"].gt(0)].groupby("definition").size()
    peer_checks = pd.DataFrame(
        [
            ("All 13 NY metros in each definition", all(
                set(_group["cbsa_code"]) == _expected_metros
                for _, _group in peer_gaps.groupby("definition")
            ) and len(peer_gaps) == 39 and not peer_gaps.duplicated(["definition", "cbsa_code"]).any()),
            ("Cross-frame coverage is 12 metros", _coverage.get("cross_frame", 0) == 12),
            ("Character-frame coverage is 12 metros", _coverage.get("character", 0) == 12),
            ("Size-and-region coverage is 13 metros", _coverage.get("size_region", 0) == 13),
            ("Missing medians correspond to empty groups", (
                peer_gaps["peer_median"].isna() == peer_gaps["group_size"].eq(0)
            ).all()),
        ],
        columns=["Check", "Passed"],
    )
    mo.vstack([mo.md("### Peer coverage checks"), mo.ui.table(peer_checks)])
    return peer_checks, peer_gaps


@app.cell
def _(peer_checks, peer_gaps):
    assert peer_checks["Passed"].all(), peer_checks.loc[~peer_checks["Passed"]].to_string(index=False)
    _tables = {}
    for _key, _label in PEER_LABELS.items():
        _rows = peer_gaps.loc[peer_gaps["definition"].eq(_key)].copy()
        _rows["Gap (pp)"] = 100 * _rows["gap"]
        _columns = ["cbsa_name", "own_growth", "peer_median", "Gap (pp)", "group_size", "assigned_count"]
        if _key == "size_region":
            _columns += ["census_region", "size_band"]
        _tables[_label] = mo.ui.table(
            _rows[_columns], page_size=13,
            format_mapping={"own_growth": "{:+.2%}", "peer_median": "{:+.2%}", "Gap (pp)": "{:+.2f}"},
        )
    mo.vstack([mo.md("### 3a. Gap by definition"), mo.ui.tabs(_tables)])
    return


@app.cell
def _(peer_gaps):
    _covered = peer_gaps.dropna(subset=["gap"])
    _tools = [
        alt.Tooltip("cbsa_name:N", title="NY metro"), alt.Tooltip("own_growth:Q", format="+.2%"),
        alt.Tooltip("peer_median:Q", format="+.2%"), alt.Tooltip("group_size:Q", title="Peers used"),
    ]
    _base = alt.Chart(_covered).encode(
        y=alt.Y("cbsa_name:N", sort=alt.SortField("gap", order="descending"),
                title=None, axis=alt.Axis(labelLimit=235)),
        tooltip=_tools,
    )
    _x = alt.X("own_growth:Q", title="Population change", axis=alt.Axis(format="%"))
    _link = _base.mark_rule(color=PALETTE["neutral"]["outline"]).encode(x=_x, x2="peer_median:Q")
    _dots = _base.transform_fold(["own_growth", "peer_median"], as_=["Endpoint", "Rate"]).mark_circle(
        size=70,
    ).encode(
        x=alt.X("Rate:Q", title="Population change", axis=alt.Axis(format="%")),
        color=alt.Color("Endpoint:N", scale=alt.Scale(
            domain=["own_growth", "peer_median"], range=[METRO_COLOR, COMPARISON_COLOR],
        ), legend=alt.Legend(labelExpr="datum.label === 'own_growth' ? 'NY metro' : 'Peer median'")),
    )
    peer_dumbbell = (_link + _dots).properties(width=280, height=310).facet(
        facet=alt.Facet("Comparison:N", sort=list(PEER_LABELS.values()), title=None),
        columns=1, title="3b. NY metros and their peer medians",
    ).resolve_scale(y="independent")
    mo.ui.altair_chart(peer_dumbbell)
    return (peer_dumbbell,)


@app.cell
def _(peer_gaps):
    _covered = peer_gaps.dropna(subset=["gap"])
    _domain = [-0.08, 0.08]
    _reference = alt.Chart(_covered).mark_rule(
        color=PALETTE["neutral"]["outline"], strokeDash=[4, 3],
    ).encode(
        x=alt.datum(_domain[0]), y=alt.datum(_domain[0]),
        x2=alt.datum(_domain[1]), y2=alt.datum(_domain[1]),
    )
    _points = alt.Chart(_covered).mark_circle(size=64, color=METRO_COLOR).encode(
        x=alt.X("own_growth:Q", title="NY metro growth", scale=alt.Scale(domain=_domain),
                axis=alt.Axis(format="%")),
        y=alt.Y("peer_median:Q", title="Peer median growth", scale=alt.Scale(domain=_domain),
                axis=alt.Axis(format="%")),
        tooltip=["cbsa_name:N", alt.Tooltip("own_growth:Q", format="+.2%"),
                 alt.Tooltip("peer_median:Q", format="+.2%"), "group_size:Q"],
    )
    peer_scatter = (_reference + _points).properties(width=220, height=220).facet(
        column=alt.Column("Comparison:N", sort=list(PEER_LABELS.values()), title=None),
        title="3c. Growth against the peer median",
    )
    mo.ui.altair_chart(peer_scatter)
    return (peer_scatter,)


@app.cell
def _(peer_gaps):
    agreement = peer_gaps.pivot(index="cbsa_name", columns="definition", values="gap")[
        list(PEER_LABELS)
    ].rename(columns=PEER_LABELS)
    _above = agreement.gt(0).any(axis=1)
    _below = agreement.lt(0).any(axis=1)
    agreement["Sign flip"] = _above & _below
    agreement["All three available"] = agreement[list(PEER_LABELS.values())].notna().all(axis=1)
    agreement["Agreement"] = "Mixed or tied"
    agreement.loc[agreement["Sign flip"], "Agreement"] = "Sign flip"
    agreement.loc[agreement[list(PEER_LABELS.values())].lt(0).all(axis=1), "Agreement"] = "Below all three"
    agreement.loc[agreement[list(PEER_LABELS.values())].gt(0).all(axis=1), "Agreement"] = "Above all three"
    agreement.loc[~agreement["All three available"], "Agreement"] = "Incomplete coverage"
    _display = agreement.reset_index()
    _display[list(PEER_LABELS.values())] *= 100
    mo.vstack([
        mo.md("### 3d. Agreement across definitions\n\nGaps in percentage points. Sign flips use unrounded gaps."),
        mo.ui.table(_display, page_size=13, format_mapping={
            _name: "{:+.2f}" for _name in PEER_LABELS.values()
        }),
    ])
    return (agreement,)


@app.cell
def _(con, national):
    # Use the governed long list in place so the displayed names and ranks
    # follow the same source as the lists used to calculate the medians.
    _examples = {"Watertown": "48060", "Buffalo": "15380", "Poughkeepsie": "28880"}
    peer_examples = pd.concat([
        run_sql(con, PEER_LIST_SQL, cbsa_code=_code).assign(Subject=_name)
        for _name, _code in _examples.items()
    ], ignore_index=True).query("peer_type in ['cross_frame', 'character']").merge(
        national[["cbsa_code", "growth_rate"]].rename(columns={"cbsa_code": "peer_cbsa_code"}),
        on="peer_cbsa_code", how="left", validate="many_to_one",
    )
    peer_examples["Comparison"] = peer_examples["peer_type"].map(PEER_LABELS)
    _tables = {
        _name: mo.ui.table(
            peer_examples.loc[peer_examples["Subject"].eq(_name), [
                "Comparison", "peer_rank", "peer_cbsa_name", "growth_rate",
            ]],
            page_size=20, format_mapping={"growth_rate": "{:+.2%}"},
        )
        for _name in _examples
    }
    mo.vstack([mo.md("### 3e. Who are the assigned frame peers?"), mo.ui.tabs(_tables)])
    return (peer_examples,)


@app.cell(hide_code=True)
def _():
    mo.md("""
    ### QS3 reads · 2026-12-24 · For Dan’s review

    - Eight of the 12 metros with all three comparisons trailed each peer median.
      No New York metro beat all three. Four changed sides: Buffalo, Ithaca,
      New York–Newark–Jersey City, and Kiryas Joel–Poughkeepsie–Newburgh.
    - Poughkeepsie beat the two frame medians by 4.35 and 4.70 percentage points,
      and trailed the Northeast size-band median by 0.91 points. Buffalo beat the
      two frame medians by 2.09 and 0.67 points, and trailed its size-band median by 1.20 points.
    - Watertown trailed all three medians. The gap ranged from 3.94 points
      against its Northeast size band to 9.48 against its character peers.
    - Elmira lacked both frame comparisons and trailed the median of its 19
      Northeast size-band peers by 8.07 points.
    """)
    return


@app.cell(hide_code=True)
def _():
    mo.md("""
    ## QS4. What drove population change?

    ACS five-year estimates describe population by place of birth. Native-born
    change combines births, deaths and migration. Foreign-born stock change
    also differs from net international migration.

    Census Population Estimates Program (PEP) components cover ten full years
    from July 2012 to July 2022. PEP's two July 2020 population estimates use
    different census bases. We show the difference separately from the
    components and the published residual. ACS supplies the ranking.
    """)
    return


@app.cell
def _(con):
    pep_annual = load_pep_annual(con)
    pep_components = sum_pep_components(con, pep_annual, PEP_START, PEP_END)
    acs_nativity = run_sql(
        con, SQL_DIR / "growth_nativity.sql", downstate=DOWNSTATE, seed_path=SEED,
        year_a=YEAR_A, year_b=YEAR_B,
    )
    irs_domestic = run_sql(con, SQL_DIR / "growth_irs_domestic.sql").query("bucket == 'us'").copy()
    return acs_nativity, irs_domestic, pep_annual, pep_components


@app.cell
def _(acs_nativity, benchmarks, irs_domestic, pep_annual, pep_components, ranking):
    _keys = ["geography_type", "geo_id", "vintage"]
    _annual = pep_annual.pivot(index=[*_keys, "year"], columns="component", values="people").sort_index()
    _stock_diffs = _annual.groupby(level=_keys)["population"].diff().dropna()
    _parts = list(COMPONENT_LABELS)
    _coverage = pep_annual.groupby(["geography_type", "geo_id", "component"]).size()
    _expected_periods = _coverage.index.get_level_values("component").map(
        {"population": 17, **dict.fromkeys([*_parts, "population_change"], 15)},
    )
    _benchmark = pep_components.query("geography_type == 'benchmark'").set_index("geo_id")
    _cs = pep_components.query("geography_type == 'cbsa'")
    _acs = acs_nativity.query("geography_type == 'cbsa'").set_index("geo_id")
    _ranked = ranking.set_index("cbsa_code")
    _nativity_benchmarks = acs_nativity.query("geography_type == 'benchmark'").set_index("geo_id")
    _acs_benchmarks = benchmarks.set_index("geography")
    _reconcile = [*_parts, "population_change", "pop_a", "pop_b", "vintage_break", "stock_change"]
    _expected_ids = set(_ranked.index)
    qs4_checks = pd.DataFrame([
        ("PEP covers all 27 ranked CBSAs and four NY benchmarks",
         set(_cs["geo_id"]) == _expected_ids and set(_benchmark.index) == {
             "NY State", "NYC (five counties)", "Downstate outside NYC", "Rest of State",
         }),
        ("Each PEP geography has 17 stocks and 15 full years per component",
         _coverage.eq(_expected_periods).all() and len(pep_annual) == 31 * (17 + 5 * 15)),
        ("All PEP values cover all member counties",
         pep_annual["people"].notna().all()
         and pep_annual["matched_counties"].eq(pep_annual["expected_counties"]).all()),
        ("Annual PEP components add to published population change",
         _annual[_parts].sum(axis=1, min_count=len(_parts)).equals(_annual["population_change"])),
        ("Within-vintage stock changes match the annual changes",
         _stock_diffs.eq(_annual.loc[_stock_diffs.index, "population_change"]).all()),
        ("Ten component years plus the July 2020 break equal endpoint stock change",
         pep_components["intervals"].eq(PEP_END - PEP_START).all()
         and pep_components["stock_change"].eq(
             pep_components["population_change"] + pep_components["vintage_break"],
         ).all()),
        ("NYC, the rest of Downstate and Rest of State add to New York State",
         _benchmark.drop(index="NY State")[_reconcile].sum().eq(
             _benchmark.loc["NY State", _reconcile],
         ).all()),
        ("ACS native-born plus foreign-born matches both QS1 endpoints",
         set(_acs.index) == _expected_ids and set(_nativity_benchmarks.index) == set(_acs_benchmarks.index)
         and all(
             (_acs[f"native_{_end}"] + _acs[f"foreign_{_end}"]).eq(_ranked[f"pop_{_end}"]).all()
             and (_nativity_benchmarks[f"native_{_end}"] + _nativity_benchmarks[f"foreign_{_end}"])
             .eq(_acs_benchmarks[f"pop_{_end}"]).all()
             for _end in ("a", "b")
         )),
        ("IRS domestic totals cover five filing years for every full CBSA",
         len(irs_domestic) == 27 and set(irs_domestic["cbsa_code"]) == _expected_ids
         and irs_domestic["net_exemptions"].notna().all()
         and all(irs_domestic[f"usable_{_direction}_county_years"].eq(
             irs_domestic["expected_county_years"],
         ).all() for _direction in ("in", "out"))
         and irs_domestic.set_index("cbsa_code")["expected_county_years"]
         .eq(_ranked["county_count"] * 5).all()),
        ("ACS about-flat flag uses unrounded absolute change under 1%",
         ranking["about_flat"].eq(ranking["pop_change"].abs() < ranking["pop_a"] * 0.01).all()),
    ], columns=["Check", "Passed"])
    mo.vstack([mo.md("### QS4 verification"), mo.ui.table(qs4_checks)])
    return (qs4_checks,)


@app.cell
def _(acs_nativity, qs4_checks, ranking):
    assert qs4_checks["Passed"].all(), qs4_checks.loc[~qs4_checks["Passed"]].to_string(index=False)
    _rows = ranking[["cbsa_code", "cbsa_name", "pop_a"]].merge(
        acs_nativity.query("geography_type == 'cbsa'"),
        left_on="cbsa_code", right_on="geo_id", validate="one_to_one",
    )
    nativity_bars = growth_component_chart(
        _rows, {"native_change": "Native-born", "foreign_change": "Foreign-born"},
        [COMPARISON_COLOR, METRO_COLOR], title="4a. ACS population change by nativity",
        subtitle="2010–14 to 2020–24 ACS estimates · Change relative to initial total population",
    )
    mo.ui.altair_chart(nativity_bars)
    return (nativity_bars,)


@app.cell
def _(pep_components, ranking):
    _rows = ranking[["cbsa_code", "cbsa_name"]].merge(
        pep_components.query("geography_type == 'cbsa'"),
        left_on="cbsa_code", right_on="geo_id", validate="one_to_one",
    )
    pep_component_bars = growth_component_chart(
        _rows, COMPONENT_LABELS, COMPONENT_COLORS,
        title="4b. PEP components of metro and micro population change",
        subtitle="July 2012–July 2022 · July 2020 revision shown separately in 5e",
    )
    mo.ui.altair_chart(pep_component_bars)
    return (pep_component_bars,)


@app.cell
def _(pep_annual):
    _examples = {"NY State": "NY State", NYC_CBSA: "New York metro",
                 "10580": "Albany metro", "45060": "Syracuse metro"}
    _rows = pep_annual.loc[
        pep_annual["geo_id"].isin(_examples) &
        pep_annual["component"].isin(list(COMPONENT_LABELS)[:3])
    ].copy()
    _rows["Area"] = _rows["geo_id"].map(_examples)
    _rows["Component"] = _rows["component"].map(COMPONENT_LABELS)
    _base = alt.Chart(_rows).encode(
        x=alt.X("year:Q", title="July endpoint", scale=alt.Scale(zero=False),
                axis=alt.Axis(values=[2011, 2014, 2017, 2020, 2023, 2025], format="d")),
    )
    _break = _base.transform_filter(alt.datum.year == 2020).transform_aggregate(
        groupby=["year"],
    ).mark_rule(color=PALETTE["neutral"]["outline"], strokeDash=[3, 3])
    # Annual values are full July-to-July intervals. Split the series by
    # vintage so no segment crosses from a V2020 interval to a V2025 interval.
    _line = _base.mark_line(point=True).encode(
        y=alt.Y("people:Q", title="People", axis=alt.Axis(format="~s")),
        detail="vintage:N",
        color=alt.Color("Component:N", scale=alt.Scale(
            domain=list(COMPONENT_LABELS.values())[:3], range=COMPONENT_COLORS[:3],
        ), legend=alt.Legend(orient="top", columns=3)),
        tooltip=["Area:N", "Component:N", "vintage:N",
                 alt.Tooltip("year:Q", format="d"), alt.Tooltip("people:Q", format="+,.0f")],
    )
    annual_components = (_break + _line).properties(width=290, height=155).facet(
        facet=alt.Facet("Area:N", sort=list(_examples.values()), title=None),
        columns=2,
        title=alt.Title(
            "4c. Annual PEP components, New York State and selected metros",
            subtitle="July-to-July intervals · Vertical rule marks the vintage change · Each panel has its own y scale",
        ),
    ).resolve_scale(y="independent")
    mo.ui.altair_chart(annual_components)
    return (annual_components,)


@app.cell
def _(irs_domestic, pep_annual):
    # Compare signs for filing destination years and PEP July endpoints with
    # the same year labels. The sources count different universes and periods.
    _pep = pep_annual.query(
        "geography_type == 'cbsa' and component == 'domestic_migration' and 2018 <= year <= 2022",
    ).groupby("geo_id", as_index=False)["people"].sum().rename(columns={"people": "PEP net people"})
    irs_comparison = irs_domestic.merge(_pep, left_on="cbsa_code", right_on="geo_id", validate="one_to_one")
    irs_comparison["Panel"] = irs_comparison["cbsa_code"].eq(NYC_CBSA).map(
        {True: "New York metro", False: "Other New York CBSAs"},
    )
    irs_bars = alt.Chart(irs_comparison).mark_bar(color=METRO_COLOR).encode(
        x=alt.X("net_exemptions:Q", title="Net IRS exemptions", axis=alt.Axis(format="~s", tickCount=6)),
        y=alt.Y("cbsa_name:N", title=None, sort="x", axis=alt.Axis(labelLimit=260)),
        tooltip=["cbsa_name:N", alt.Tooltip("net_exemptions:Q", title="IRS net exemptions", format="+,.0f"),
                 alt.Tooltip("PEP net people:Q", format="+,.0f")],
    ).properties(width=510, height=alt.Step(17)).facet(
        row=alt.Row("Panel:N", title=None, sort=["New York metro", "Other New York CBSAs"],
                    header=alt.Header(labelAngle=0, labelAlign="left")),
        title=alt.Title(
            "4d. Domestic migration in IRS filings, 2018–2022",
            subtitle="Exemptions proxy for people · Each panel has its own x scale",
        ),
    ).resolve_scale(x="independent", y="independent")
    _table = irs_comparison[["cbsa_name", "net_exemptions", "PEP net people"]].rename(
        columns={"cbsa_name": "CBSA", "net_exemptions": "IRS net exemptions"},
    )
    mo.vstack([
        mo.ui.altair_chart(irs_bars),
        mo.md("IRS destination filing years and PEP July endpoints have different coverage and time windows."),
        mo.ui.table(_table, format_mapping={
            "IRS net exemptions": "{:+,.0f}", "PEP net people": "{:+,.0f}",
        }),
    ])
    return irs_bars, irs_comparison


@app.cell
def _(pep_components):
    _order = ["NY State", "NYC (five counties)", "Downstate outside NYC", "Rest of State"]
    regional_components = pep_components.set_index("geo_id").loc[_order, [
        *COMPONENT_LABELS, "population_change", "vintage_break", "stock_change",
    ]].rename_axis("Geography").reset_index().rename(columns={
        **COMPONENT_LABELS, "population_change": "Sum of components",
        "vintage_break": "July 2020 revision", "stock_change": "Endpoint stock change",
    })
    mo.vstack([
        mo.md(
            "### 4e. PEP components within New York State\n\n"
            "The three regional rows add to New York State. The July 2020 revision plus "
            "the sum of components equals the change between the July 2012 and July 2022 stocks."
        ),
        mo.ui.table(regional_components, format_mapping={
            _column: "{:+,.0f}" for _column in regional_components.columns if _column != "Geography"
        }),
    ])
    return (regional_components,)


@app.cell
def _(pep_components, ranking):
    methods_comparison = ranking[["cbsa_code", "cbsa_name", "pop_change", "growth_rate", "about_flat"]].merge(
        pep_components.query("geography_type == 'cbsa'")[
            ["geo_id", "pop_a", "stock_change", "population_change", "vintage_break"]
        ],
        left_on="cbsa_code", right_on="geo_id", validate="one_to_one",
    )
    methods_comparison["pep_rate"] = methods_comparison["stock_change"] / methods_comparison["pop_a"]
    _display = methods_comparison.rename(columns={
        "cbsa_name": "CBSA", "pop_change": "ACS change", "growth_rate": "ACS change (%)",
        "about_flat": "ACS about flat", "stock_change": "PEP stock change", "pep_rate": "PEP stock change (%)",
        "population_change": "PEP sum of components", "vintage_break": "PEP July 2020 revision",
    }).drop(columns=["cbsa_code", "geo_id", "pop_a"])
    mo.vstack([
        mo.md(
            "### 5b and 5e. Descriptive flat flag and ACS–PEP comparison\n\n"
            "About flat means absolute unrounded ACS change under 1%. "
            "ACS compares pooled 2010–14 and 2020–24 estimates. PEP compares July 2012 and July 2022 "
            "stocks, with the July 2020 revision shown separately from the component sum."
        ),
        mo.ui.table(_display, page_size=27, format_mapping={
            _column: ("{:+.2%}" if _column.endswith("(%)") else "{:+,.0f}")
            for _column in _display.columns if _column not in {"CBSA", "ACS about flat"}
        }),
    ])
    return (methods_comparison,)


@app.cell(hide_code=True)
def _():
    mo.md("""
    ### QS4 reads · 2026-12-28 · For Dan’s review

    - Across the ACS endpoints, 14 of the 27 CBSAs lost native-born residents and
      gained foreign-born residents. In Kingston, a gain of 1,406 foreign-born
      residents outweighed a decline of 403 native-born residents.
    - PEP estimates positive net international migration in all 27 CBSAs over
      July 2012–July 2022. The summed components were positive in three. Albany
      and Monticello had negative balances before adding international migration.
      In Kiryas Joel–Poughkeepsie–Newburgh, births minus deaths already exceeded
      the domestic migration loss.
    - Statewide, net domestic migration was −1.99 million, net international
      migration was +690,070, and births minus deaths added 659,426. The components
      and residual sum to −646,823. Adding the separate July 2020 revision of
      +785,486 yields an endpoint gain of 138,663.
    - New York State’s annual net international migration rose from 28,772 in the
      year ending July 2021 to 290,637 in the year ending July 2024, then fell to
      95,634 in the year ending July 2025. All three estimates are from V2025.
    - IRS filings and PEP agree on the direction of domestic migration in 23 of
      27 CBSAs when grouped by the same 2018–2022 year labels. The IRS shows net
      losses in 22 CBSAs and PEP in 24. IRS counts exemptions by destination
      filing year, and PEP estimates people moving in July-to-July intervals.
    """)
    return


@app.function
def growth_component_chart(rows, labels, colors, title, subtitle):
    # Express each component against the same starting population so the
    # largest metro doesn't set the scale for every other area's bars.
    long = rows.melt(
        id_vars=["cbsa_name", "pop_a"], value_vars=list(labels),
        var_name="component", value_name="people",
    )
    long["Component"] = long["component"].map(labels)
    long["share"] = long["people"] / long["pop_a"]
    return alt.Chart(long).mark_bar().encode(
        x=alt.X("share:Q", title="Share of starting population", stack="zero", axis=alt.Axis(format="%")),
        y=alt.Y("cbsa_name:N", title=None, sort=rows["cbsa_name"].tolist(), axis=alt.Axis(labelLimit=260)),
        color=alt.Color("Component:N", scale=alt.Scale(
            domain=list(labels.values()), range=colors,
        ), legend=alt.Legend(orient="top", columns=2)),
        tooltip=["cbsa_name:N", "Component:N", alt.Tooltip("people:Q", format="+,.0f"),
                 alt.Tooltip("share:Q", format="+.2%")],
    ).properties(width=530, height=alt.Step(17), title=alt.Title(title, subtitle=subtitle))


@app.function
def area_color():
    # Keep the same visual hierarchy in the rate and people views.
    return alt.Color("cbsa_type:N", title="Area type", scale=alt.Scale(
        domain=["metro", "micro"], range=[METRO_COLOR, COMPARISON_COLOR],
    ))


@app.function
def draw_growth_map(areas, counties, norm, title, subtitle):
    colors = PALETTE["diverging"]
    neutral = PALETTE["neutral"]
    cmap = LinearSegmentedColormap.from_list(
        "population_change", [colors["worse"], colors["midpoint"], colors["better"]],
    )
    fig, ax = plt.subplots(figsize=(6.4, 5.7), layout="constrained")
    # A shared state silhouette keeps counties outside CBSAs visible in gray.
    outline = gpd.GeoSeries([counties.union_all()], crs=counties.crs)
    outline.plot(ax=ax, color=neutral["missing_fill"])
    areas.plot(
        ax=ax, column="growth_rate", cmap=cmap, norm=norm,
        edgecolor=neutral["outline"], linewidth=0.45,
    )
    outline.boundary.plot(ax=ax, color=neutral["outline"], linewidth=0.55)
    ax.set_axis_off()
    fig.suptitle(f"{title}\n{subtitle}", x=0.04, ha="left", color=neutral["text"], fontsize=11)
    colorbar = fig.colorbar(
        plt.cm.ScalarMappable(norm=norm, cmap=cmap), ax=ax, orientation="horizontal",
        fraction=0.065, shrink=0.70, pad=0.025, format=PercentFormatter(xmax=1, decimals=0),
        ticks=[-norm.vmax, -norm.vmax / 2, 0, norm.vmax / 2, norm.vmax],
    )
    colorbar.set_label("Population change, 2010–14 to 2020–24 ACS")
    plt.close(fig)
    return fig


if __name__ == "__main__":
    app.run()
