import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")

with app.setup:
    import sys
    from pathlib import Path

    import marimo as mo
    import matplotlib.pyplot as plt
    import pandas as pd
    from geopandas import GeoSeries, points_from_xy
    from matplotlib import font_manager
    from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    from matplotlib.ticker import PercentFormatter

    HERE = Path(__file__).resolve().parent
    ISSUES = HERE.parents[2]
    FOUNDATIONS = ISSUES.parents[1] / "foundations"
    OUTPUT_DIR = HERE / "output"
    DRAFTS_DIR = OUTPUT_DIR / "drafts"
    EXPORT_WIDTH, EXPORT_DPI = 1456, 200
    sys.path[:0] = [
        str(HERE),
        str(ISSUES / "_shared" / "act_1"),
        str(FOUNDATIONS / "visual_library" / "chart_engine_py"),
    ]
    from chart_engine.theme import Theme
    from duckdb_helpers import connect_duckdb
    from growth_common import (
        SQL_DIR, drawable_count, load_growth, load_growth_maps, load_peer_gaps,
        load_pep_annual, run_sql, sum_pep_components,
    )

    THEME = Theme.default()
    _installed = {font.name for font in font_manager.fontManager.ttflist}
    FONT = next((name for name in (THEME.font_family(), "Arial") if name in _installed), "sans-serif")


@app.cell(hide_code=True)
def _():
    mo.md("""
    # New York population growth · print drafts

    ## e1. Population growth ranking
    """)
    return


@app.cell
def _():
    with connect_duckdb() as con:
        ranking, national_growth, benchmarks, national_metros, national_median = load_growth(con)

    # Recheck the approved reads before drawing. The ranking includes the full
    # population of any 2023 CBSA with a New York county, including across state lines.
    _metros = ranking.loc[ranking["cbsa_type"].eq("metro"), "growth_rate"]
    _micros = ranking.loc[ranking["cbsa_type"].eq("micro"), "growth_rate"]
    _rates = benchmarks.set_index("geography")["growth_rate"]
    _ny_metro = ranking.set_index("cbsa_code").loc["35620"]
    _rollups = sum(
        (ranking[f"pop_{end}"].eq(ranking[f"county_pop_{end}"])
         & ranking[f"county_count_{end}"].eq(ranking["county_count"])).sum()
        for end in ("a", "b")
    )
    ranking_checks = pd.DataFrame([
        ("Unique CBSAs with growth rates", len(ranking.dropna(subset=["growth_rate"]).drop_duplicates("cbsa_code")), 27),
        ("Metro rows", len(_metros), 13),
        ("Micro rows", len(_micros), 14),
        ("Endpoint populations matching complete county rollups", _rollups, 54),
        ("Metros at or above the national median", int(_metros.ge(national_median).sum()), 0),
        ("Metros about flat", int(_metros.abs().lt(0.01).sum()), 3),
        ("Micros down 1% or more", int(_micros.le(-0.01).sum()), 12),
        ("National metro cohort", len(national_metros), 388),
        ("National metro median, %", round(100 * national_median, 2), 5.28),
        ("NY State change, %", round(100 * _rates["NY State"], 2), 1.32),
        ("Downstate change, %", round(100 * _rates["Downstate"], 2), 2.04),
        ("Rest of State change, %", round(100 * _rates["Rest of State"], 2), 0.01),
        ("New York metro's NY counties change, %", round(100 * _ny_metro["ny_growth_rate"], 2), 2.04),
    ], columns=["Check", "Observed", "Expected"])
    ranking_checks["Passed"] = ranking_checks["Observed"].eq(ranking_checks["Expected"])
    assert ranking_checks["Passed"].all(), ranking_checks.loc[~ranking_checks["Passed"]].to_string(index=False)
    ranking_benchmarks = {
        "NY State": _rates["NY State"],
        "Downstate": _rates["Downstate"],
        "Rest of State": _rates["Rest of State"],
        "National metro median": national_median,
    }
    mo.ui.table(ranking_checks)
    return national_growth, ranking, ranking_benchmarks


@app.cell
def _():
    # The settings cell owns the labels, palette, display bounds and draft path.
    ranking_settings = {
        "title": "Every New York metro grew more slowly\nthan the national median",
        "subtitle": "Population change in New York’s 13 metros and 14 micros",
        "source": (
            "Source: Census Bureau ACS 2010–14 and 2020–24 five-year estimates. OMB 2023 boundaries.\n"
            "All member counties count. The New York metro’s New York counties alone grew 2.04%.\n"
            "The national median covers 388 metros with both estimates, including six in Puerto Rico."
        ),
        "flat_note": "Shading marks changes under 1% in either direction (about flat).",
        "limits": (-0.083, 0.068),
        "ticks": [-0.08, -0.06, -0.04, -0.02, 0, 0.02, 0.04, 0.06],
        "group_labels": {"metro": "Metros", "micro": "Micros"},
        "benchmark_labels": {
            "Rest of State": ("Rest of State", 1.025, "right", -3),
            "NY State": ("NY State", 1.086, "center", 0),
            "Downstate": ("Downstate", 1.025, "center", 0),
            "National metro median": ("National metro median", 1.086, "center", 0),
        },
        "colors": {key: THEME.color(token) for key, token in {
            "text": "neutral.text",
            "muted": "neutral.text_muted",
            "background": "neutral.background_white",
            "flat": "neutral.grid_minor",
            "axis": "neutral.border",
            "benchmark": "neutral.outline",
            "metro": "highlight.selection",
            "micro": "neutral.comparison_fill",
        }.items()},
        "filename": "e1-growth-ranking.png",
    }
    return (ranking_settings,)


@app.cell
def _(ranking, ranking_benchmarks, ranking_settings):
    with plt.rc_context({"font.family": FONT}):
        ranking_figure = draw_ranking(ranking, ranking_benchmarks, ranking_settings)
        ranking_draft = save(ranking_figure, ranking_settings["filename"])
        save(ranking_figure, ranking_settings["filename"], draft=False)
        plt.close(ranking_figure)
    mo.image(src=ranking_draft, alt=ranking_settings["title"], width="100%")
    return (ranking_draft,)


@app.cell(hide_code=True)
def _():
    mo.md("""
    ## e2. County population change
    """)
    return


@app.cell
def _(ranking):
    with connect_duckdb() as _con:
        cbsa_overlay, county_growth, county_map = load_growth_maps(_con, ranking)

    # Check the coverage and the geography behind the title against county
    # populations. Region rates divide the sums of the two endpoint stocks.
    _regional = county_growth.groupby("redc_region")[["pop_a", "pop_b"]].sum()
    _regional_rates = _regional["pop_b"] / _regional["pop_a"] - 1
    _losses = county_growth.loc[county_growth["growth_rate"].lt(0), "redc_region"].value_counts()
    _county_rates = county_growth.set_index("county_geoid")["growth_rate"]
    county_checks = pd.DataFrame([
        ("County areas with drawable geometry and rates", drawable_count(county_map), 62),
        ("County endpoint populations", county_growth[["pop_a", "pop_b"]].notna().sum().sum(), 124),
        ("Clipped 2023 CBSA outlines", drawable_count(cbsa_overlay), 27),
        ("Counties outside a CBSA", int(county_growth["cbsa_code"].isna().sum()), 11),
        ("Mid-Hudson change, %", round(100 * _regional_rates["Mid-Hudson"], 2), 4.16),
        ("Capital Region change, %", round(100 * _regional_rates["Capital Region"], 2), 2.56),
        ("Southern Tier counties with a loss", _losses["Southern Tier"], 7),
        ("North Country counties with a loss", _losses["North Country"], 6),
        ("Orange County change, %", round(100 * _county_rates["36071"], 2), 8.57),
        ("Saratoga County change, %", round(100 * _county_rates["36091"], 2), 7.09),
        ("Franklin County change, %", round(100 * _county_rates["36033"], 2), -9.34),
        ("Chemung County change, %", round(100 * _county_rates["36015"], 2), -7.37),
    ], columns=["Check", "Observed", "Expected"])
    county_checks["Passed"] = county_checks["Observed"].eq(county_checks["Expected"])
    assert county_checks["Passed"].all(), county_checks.loc[~county_checks["Passed"]].to_string(index=False)
    mo.ui.table(county_checks)
    return cbsa_overlay, county_map


@app.cell
def _():
    county_settings = {
        "title": "Growth around Albany and the Mid-Hudson\nstood out amid widespread losses",
        "subtitle": "Population change in all 62 New York counties",
        "legend": "County population change",
        "overlay_label": "Metro and micro area boundaries",
        "source": (
            "Source: Census Bureau ACS 2010–14 and 2020–24 five-year estimates. OMB 2023 boundaries.\n"
            "Metro and micro area outlines are shown within New York."
        ),
        "limits": (-0.10, 0.10),
        "ticks": [-0.10, -0.05, 0, 0.05, 0.10],
        # County GEOID, label and point offset from an interior point of the county.
        "labels": {
            "36033": ("Franklin", (-25, 29)),
            "36091": ("Saratoga", (55, 5)),
            "36015": ("Chemung", (-8, -26)),
            "36071": ("Orange", (-42, -14)),
        },
        "colors": {key: THEME.color(token) for key, token in {
            "text": "neutral.text",
            "muted": "neutral.text_muted",
            "background": "neutral.background_white",
            "county_edge": "neutral.background_white",
            "state_edge": "neutral.outline",
            "cbsa_edge": "neutral.text_muted",
            "loss": "diverging.worse",
            "zero": "diverging.midpoint",
            "gain": "diverging.better",
        }.items()},
        "filename": "e2-county-growth-map.png",
    }
    return (county_settings,)


@app.cell
def _(cbsa_overlay, county_map, county_settings):
    with plt.rc_context({"font.family": FONT}):
        county_figure = draw_county_map(county_map, cbsa_overlay, county_settings)
        county_draft = save(county_figure, county_settings["filename"])
        plt.close(county_figure)
    mo.image(src=county_draft, alt=county_settings["title"], width="100%")
    return (county_draft,)


@app.cell
def _(county_settings):
    county_labeled_settings = {
        **county_settings,
        "metro_tags": {
            # CBSA code, city anchor (longitude, latitude), label offset in points.
            "10580": ("Albany", (-73.756, 42.653), (12, -4), "left"),
            "35620": ("New York City", (-73.990, 40.730), (-8, -12), "right"),
            "15380": ("Buffalo", (-78.879, 42.886), (-7, -5), "right"),
            "40380": ("Rochester", (-77.611, 43.157), (0, 9), "center"),
        },
        "filename": "e2-county-growth-map-labeled.png",
    }
    return (county_labeled_settings,)


@app.cell
def _(cbsa_overlay, county_labeled_settings, county_map):
    with plt.rc_context({"font.family": FONT}):
        _figure = draw_county_map(county_map, cbsa_overlay, county_labeled_settings)
        county_labeled_draft = save(_figure, county_labeled_settings["filename"])
        save(_figure, county_labeled_settings["filename"], draft=False)
        plt.close(_figure)
    mo.image(src=county_labeled_draft, alt=county_labeled_settings["title"], width="100%")
    return (county_labeled_draft,)


@app.cell(hide_code=True)
def _():
    mo.md("""
    ## e3. Buffalo and Watertown compared with peers
    """)
    return


@app.cell
def _(national_growth, ranking):
    with connect_duckdb() as _con:
        _gaps = load_peer_gaps(_con, national_growth)

    # Every comparison uses the same ACS growth rate for the subject. The
    # three medians can differ because the definition changes the peer set.
    _matrix = _gaps.pivot(index="cbsa_code", columns="definition", values="gap")
    _complete = _matrix.dropna()
    peer_examples = _gaps.loc[_gaps["cbsa_code"].isin(["48060", "15380"])].copy()
    _rates = ranking.set_index("cbsa_code")["growth_rate"]
    peer_print_checks = pd.DataFrame([
        ("Metros with three comparisons", len(_complete), 12),
        ("Metros below every peer median", int(_complete.lt(0).all(axis=1).sum()), 8),
        ("Watertown comparisons below its peer median", int(_matrix.loc["48060"].lt(0).sum()), 3),
        ("Buffalo gaps vs. cross-frame, character and size/region, pp",
         tuple(round(100 * _matrix.loc["15380", _key], 2) for _key in ("cross_frame", "character", "size_region")),
         (2.09, 0.67, -1.20)),
        ("Example comparisons with the ranking's ACS rate",
         int(peer_examples["own_growth"].eq(peer_examples["cbsa_code"].map(_rates)).sum()), 6),
    ], columns=["Check", "Observed", "Expected"])
    peer_print_checks["Passed"] = peer_print_checks["Observed"].eq(peer_print_checks["Expected"])
    assert peer_print_checks["Passed"].all(), peer_print_checks.loc[~peer_print_checks["Passed"]].to_string(index=False)
    mo.ui.table(peer_print_checks.astype({"Observed": str, "Expected": str}))
    return (peer_examples,)


@app.cell
def _():
    peer_settings = {
        "title": "Watertown lagged every peer group.\nBuffalo’s result depends on the group.",
        "subtitle": "Population growth compared with the median of three peer groups",
        "source": (
            "Source: Census Bureau ACS 2010–14 and 2020–24 five-year estimates. OMB 2023 boundaries.\n"
            "Cross-frame and character peers use Patterns in Place matches with both ACS estimates.\n"
            "The frame matches use IRS migration data that undercount some moves. Their sensitivity\n"
            "to this undercount is untested. Size and region uses Census region and starting population."
        ),
        "subjects": {"48060": "Watertown–Fort Drum", "15380": "Buffalo–Cheektowaga"},
        "peer_groups": {
            "cross_frame": "Cross frame",
            "character": "Character frame",
            "size_region": "Size and region",
        },
        "legend": ("Metro growth", "Peer median"),
        "ticks": [-0.04, 0, 0.04, 0.08],
        "limits": (-0.048, 0.084),
        "colors": {key: THEME.color(token) for key, token in {
            "text": "neutral.text", "muted": "neutral.text_muted",
            "background": "neutral.background_white", "axis": "neutral.border",
            "metro": "highlight.selection", "peer": "neutral.outline",
        }.items()},
        "filename": "e3-peer-comparisons.png",
    }
    return (peer_settings,)


@app.cell
def _(peer_examples, peer_settings):
    with plt.rc_context({"font.family": FONT}):
        _figure = draw_peer_examples(peer_examples, peer_settings)
        peer_draft = save(_figure, peer_settings["filename"])
        plt.close(_figure)
    mo.image(src=peer_draft, alt=peer_settings["title"], width="100%")
    return (peer_draft,)


@app.cell(hide_code=True)
def _():
    mo.md("""
    ## e4. Components of population change through July 2025
    """)
    return


@app.cell
def _(ranking):
    with connect_duckdb() as _con:
        print_pep_annual = load_pep_annual(_con)
        _components = sum_pep_components(_con, print_pep_annual, 2012, 2025)

    # Reconcile the extended window to the stocks. The stock revision is
    # separate from the sum and can move in either direction by geography.
    _parts = ["natural_increase", "domestic_migration", "international_migration", "residual"]
    _within_window = print_pep_annual.query("2012 < year <= 2025 and component != 'population'")
    _cbsas = _components.loc[_components["geography_type"].eq("cbsa")]
    _state = _components.set_index("geo_id").loc["NY State"]
    component_checks = pd.DataFrame([
        ("Geographies with all 13 intervals", int(_components["intervals"].eq(13).sum()), 31),
        ("Complete annual observations for each component and total",
         int((_within_window["people"].notna()
              & _within_window["matched_counties"].eq(_within_window["expected_counties"])).sum()),
         31 * 13 * 5),
        ("Component sums match reported PEP change",
         int(_components[_parts].sum(axis=1).eq(_components["population_change"]).sum()), 31),
        ("Component sums plus revision match endpoint stock changes",
         int((_components["population_change"] + _components["vintage_break"]).eq(_components["stock_change"]).sum()), 31),
        ("Ranked CBSAs with positive net international migration", int(_cbsas["international_migration"].gt(0).sum()), 27),
        ("Ranked CBSAs with a net gain from components", int(_cbsas["population_change"].gt(0).sum()), 4),
        ("NY State component sum", _state["population_change"], -357421),
        ("NY State July 2020 revision", _state["vintage_break"], 785486),
    ], columns=["Check", "Observed", "Expected"])
    component_checks["Passed"] = component_checks["Observed"].eq(component_checks["Expected"])
    assert component_checks["Passed"].all(), component_checks.loc[~component_checks["Passed"]].to_string(index=False)
    component_rows = ranking[["cbsa_code", "cbsa_name", "cbsa_type", "growth_rate"]].merge(
        _cbsas, left_on="cbsa_code", right_on="geo_id", validate="one_to_one",
    )
    assert len(component_rows) == len(ranking) == 27
    mo.ui.table(component_checks)
    return component_rows, print_pep_annual


@app.cell
def _():
    component_settings = {
        "title": "International migration softened population\nlosses across New York",
        "subtitle": "Population components as shares of July 2012 population, through July 2025",
        "source": (
            "Source: Census Bureau Population Estimates Program, V2020 and V2025. OMB 2023 boundaries.\n"
            "The July 2020 revision is separate from the components and the diamond. For New York State,\n"
            "that revision was +785,486. The 13 years of components summed to −357,421."
        ),
        "parts": {
            "domestic_migration": ("Net domestic migration", THEME.color("diverging.worse")),
            "natural_increase": ("Births minus deaths", THEME.color("highlight.selection")),
            "international_migration": ("Net international migration", THEME.color("diverging.better")),
            "residual": ("Published residual", THEME.color("neutral.outline")),
        },
        "net_label": "Net component balance",
        "group_labels": {"metro": "Metros", "micro": "Micros"},
        "limits": (-0.29, 0.17),
        "ticks": [-0.25, -0.20, -0.15, -0.10, -0.05, 0, 0.05, 0.10, 0.15],
        "colors": {key: THEME.color(token) for key, token in {
            "text": "neutral.text", "muted": "neutral.text_muted",
            "background": "neutral.background_white", "axis": "neutral.border",
        }.items()},
        "filename": "e4-pep-components.png",
    }
    return (component_settings,)


@app.cell
def _(component_rows, component_settings):
    with plt.rc_context({"font.family": FONT}):
        _figure = draw_pep_components(component_rows, component_settings)
        component_draft = save(_figure, component_settings["filename"])
        save(_figure, component_settings["filename"], draft=False)
        plt.close(_figure)
    mo.image(src=component_draft, alt=component_settings["title"], width="100%")
    return (component_draft,)


@app.cell(hide_code=True)
def _():
    mo.md("""
    ## Opener. New York and U.S. population trends
    """)
    return


@app.cell
def _(print_pep_annual):
    with connect_duckdb() as _con:
        state_trend = run_sql(_con, SQL_DIR / "growth_state_trend.sql", start=2012, end=2025)

    # Check that both vintages use the same complete U.S. geography and
    # that the source New York state rows agree with the county-derived series.
    _us = state_trend.loc[state_trend["geography"].eq("United States")]
    _ny = state_trend.loc[state_trend["geography"].eq("New York")].set_index(["vintage", "year"])
    _county_sum = print_pep_annual.query("geo_id == 'NY State' and component == 'population' and year >= 2012")
    _county_sum = _county_sum.set_index(["vintage", "year"])["people"]
    _opening = state_trend.loc[state_trend["year"].eq(2012)].set_index("geography")["population"]
    state_trend["growth"] = state_trend["population"] / state_trend["geography"].map(_opening) - 1
    _end_rates = state_trend.loc[state_trend["year"].eq(2025)].set_index("geography")["growth"]
    trend_checks = pd.DataFrame([
        ("Unique geography, vintage and year observations",
         len(state_trend.drop_duplicates(["geography", "vintage", "year"])), 30),
        ("U.S. years covering all 50 states and DC",
         int((_us["matched_states"].eq(51) & _us["distinct_states"].eq(51)).sum()), 15),
        ("NY state populations equal to county sums", int(_ny["population"].eq(_county_sum).sum()), 15),
        ("July 2020 estimates across both geographies", int(state_trend["year"].eq(2020).sum()), 4),
        ("New York endpoint growth, %", round(100 * _end_rates["New York"], 2), 2.19),
        ("U.S. endpoint growth, %", round(100 * _end_rates["United States"], 2), 8.89),
    ], columns=["Check", "Observed", "Expected"])
    trend_checks["Passed"] = trend_checks["Observed"].eq(trend_checks["Expected"])
    assert trend_checks["Passed"].all(), trend_checks.loc[~trend_checks["Passed"]].to_string(index=False)
    mo.ui.table(trend_checks)
    return (state_trend,)


@app.cell
def _():
    trend_settings = {
        "title": "New York’s population grew more slowly\nthan the nation’s",
        "subtitle": "Population change since July 2012",
        "seam_label": "July 2020 revision",
        "source": (
            "Source: Census Bureau Population Estimates Program, V2020 and V2025. U.S. totals sum the\n"
            "50 states and DC. The two July 2020 points show estimates before and after rebasing."
        ),
        "series": {"United States": THEME.color("neutral.text_muted"), "New York": THEME.color("highlight.selection")},
        "ticks": [2012, 2014, 2016, 2018, 2020, 2022, 2025],
        "colors": {key: THEME.color(token) for key, token in {
            "text": "neutral.text", "muted": "neutral.text_muted",
            "background": "neutral.background_white", "axis": "neutral.border",
        }.items()},
        "filename": "opener-ny-us-trend.png",
    }
    return (trend_settings,)


@app.cell
def _(state_trend, trend_settings):
    with plt.rc_context({"font.family": FONT}):
        _rows = state_trend.rename(columns={"year": "plot_year", "vintage": "segment"})
        _figure = draw_state_trend(_rows, trend_settings)
        trend_draft = save(_figure, trend_settings["filename"])
        plt.close(_figure)
    mo.image(src=trend_draft, alt=trend_settings["title"], width="100%")
    return (trend_draft,)


@app.cell(hide_code=True)
def _():
    mo.md("""
    ## Opener draft 2. Intercensal population through April 2020
    """)
    return


@app.cell
def _(state_trend):
    with connect_duckdb() as _con:
        _historical = run_sql(_con, SQL_DIR / "growth_intercensal_trend.sql")

    # Reuse the approved opener's V2025 stocks, with one July observation per
    # year. The April benchmark and first July estimate are distinct points.
    _recent = state_trend.loc[state_trend["vintage"].eq(2025), ["geography", "year", "population"]].copy()
    _recent["observation_date"] = pd.to_datetime(_recent.pop("year").astype(str) + "-07-01")
    _historical["observation_date"] = pd.to_datetime(_historical["observation_date"])
    _historical["segment"] = "Intercensal"
    _recent["segment"] = "Vintage 2025"
    intercensal_trend = pd.concat([_historical, _recent], ignore_index=True)

    _start, _end = pd.Timestamp("2012-07-01"), pd.Timestamp("2025-07-01")
    _april = pd.Timestamp("2020-04-01")
    _expected = set(pd.date_range(_start, _end, freq="YS-JUL")) | {_april}
    assert set(intercensal_trend["geography"]) == {"New York", "United States"}
    assert not intercensal_trend.duplicated(["geography", "observation_date"]).any()
    assert intercensal_trend["population"].gt(0).all()
    for _, _series in intercensal_trend.groupby("geography"):
        assert set(_series.loc[_series["segment"].eq("Intercensal"), "observation_date"]) == {
            _date for _date in _expected if _date <= _april
        }
        assert set(_series.loc[_series["segment"].eq("Vintage 2025"), "observation_date"]) == {
            _date for _date in _expected if _date > _april
        }

    # Axis ticks are July 1. Position the April benchmark by its fraction of
    # the July 2019–July 2020 interval, then index each series to July 2012.
    _dates = intercensal_trend["observation_date"]
    _july = pd.to_datetime(_dates.dt.year.astype(str) + "-07-01")
    _previous_july = _july - pd.DateOffset(years=1)
    intercensal_trend["plot_year"] = _dates.dt.year + (_dates - _july) / (_july - _previous_july)
    _baseline = intercensal_trend.loc[_dates.eq(_start)].set_index("geography")["population"]
    intercensal_trend["growth"] = intercensal_trend["population"] / intercensal_trend["geography"].map(_baseline) - 1

    _approved = state_trend.loc[state_trend["year"].eq(2025)].set_index("geography")["growth"]
    _revised = intercensal_trend.loc[_dates.eq(_end)].set_index("geography")["growth"]
    _comparison = pd.DataFrame({
        "Approved draft (%)": (100 * _approved).round(2),
        "Intercensal draft (%)": (100 * _revised).round(2),
    })
    _comparison["Difference (pp)"] = (_comparison["Intercensal draft (%)"] - _comparison["Approved draft (%)"]).round(2)
    mo.ui.table(_comparison.reset_index())
    return (intercensal_trend,)


@app.cell
def _(intercensal_trend, trend_settings):
    _settings = {
        **trend_settings,
        "seam_label": "Vintage 2025 starts July 2020",
        "source": (
            "Source: U.S. Census Bureau. Intercensal workbook through the April 2020 Census count.\n"
            "Vintage 2025 from July 2020 onward. U.S. totals cover the 50 states and DC."
        ),
        "filename": "opener-ny-us-trend-intercensal.png",
    }
    with plt.rc_context({"font.family": FONT}):
        _figure = draw_state_trend(intercensal_trend, _settings)
        intercensal_draft = save(_figure, _settings["filename"])
        save(_figure, _settings["filename"], draft=False)
        plt.close(_figure)
    mo.image(src=intercensal_draft, alt=_settings["title"], width="100%")
    return (intercensal_draft,)


@app.function
def draw_ranking(rows, benchmarks, settings):
    colors = settings["colors"]
    fig = plt.figure(figsize=(EXPORT_WIDTH / EXPORT_DPI, 9), dpi=EXPORT_DPI, facecolor=colors["background"])
    ax = fig.add_axes([0.365, 0.134, 0.59, 0.665], facecolor=colors["background"])

    # The regional Rest of State rate sits almost exactly on zero. Drawing
    # its own rule is sufficient to locate both the benchmark and the sign change.
    ax.axvspan(-0.01, 0.01, color=colors["flat"], zorder=0)
    for key, (label, y, align, offset) in settings["benchmark_labels"].items():
        rate = benchmarks[key]
        national = key == "National metro median"
        color = colors["muted"] if national else colors["benchmark"]
        ax.axvline(rate, color=color, lw=1.15 if national else 0.8, ls=(0, (2, 2)), zorder=1)
        ax.annotate(
            f"{label}\n{rate:+.2%}", (rate, y), xycoords=ax.get_xaxis_transform(),
            xytext=(offset, 0), textcoords="offset points", annotation_clip=False,
            ha=align, va="bottom", fontsize=8.2, color=colors["muted"],
        )

    # Rank within each area type and leave a separate heading row so readers
    # can compare the two groups at the same horizontal scale.
    ticks, labels = [], []
    row = 0
    for area_type, label in settings["group_labels"].items():
        ticks.append(row)
        labels.append(label)
        group = rows.loc[rows["cbsa_type"].eq(area_type)].sort_values("growth_rate", ascending=False)
        y = range(row + 1, row + 1 + len(group))
        rates = group["growth_rate"]
        ticks.extend(y)
        labels.extend(group["cbsa_name"].str.split(",").str[0].str.replace("-", "–"))
        ax.scatter(rates, y, s=34 if area_type == "metro" else 25, color=colors[area_type], zorder=3)
        for position, rate in zip(y, rates):
            ax.annotate(
                f"{rate:+.2%}", (rate, position), xytext=(5, 0), textcoords="offset points",
                va="center", fontsize=8.3, color=colors["text"], zorder=4,
                bbox={"facecolor": colors["background"], "edgecolor": "none", "alpha": 0.85, "pad": 0.5},
            )
        row += len(group) + 2
    ax.set_yticks(ticks, labels, fontsize=8.8, color=colors["text"])
    for tick, label in zip(ax.get_yticklabels(), labels):
        if label in settings["group_labels"].values():
            tick.set_weight("bold")
            tick.set_fontsize(10)
    ax.set_ylim(ticks[-1] + 0.75, -0.75)
    ax.set_xlim(settings["limits"])
    ax.set_xticks(settings["ticks"])
    ax.xaxis.set_major_formatter(PercentFormatter(xmax=1, decimals=0))
    ax.tick_params(axis="y", length=0, pad=7)
    ax.tick_params(axis="x", length=3, labelsize=8.5, color=colors["axis"], labelcolor=colors["muted"])
    for edge in ("top", "left", "right"):
        ax.spines[edge].set_visible(False)
    ax.spines["bottom"].set_color(colors["axis"])

    fig.text(0.045, 0.965, settings["title"], va="top", fontsize=19.5, weight="bold", color=colors["text"])
    fig.text(0.045, 0.879, settings["subtitle"], va="top", fontsize=10.5, color=colors["muted"])
    fig.text(0.045, 0.086, settings["flat_note"], va="top", fontsize=8.4, color=colors["muted"])
    fig.text(0.045, 0.062, settings["source"], va="top", fontsize=8.1, linespacing=1.4, color=colors["muted"])
    return fig


@app.function
def draw_county_map(counties, cbsas, settings):
    colors = settings["colors"]
    cmap = LinearSegmentedColormap.from_list(
        "county_change", [colors["loss"], colors["zero"], colors["gain"]],
    )
    lo, hi = settings["limits"]
    assert counties["growth_rate"].between(lo, hi).all()
    norm = TwoSlopeNorm(vmin=lo, vcenter=0, vmax=hi)
    fig = plt.figure(figsize=(EXPORT_WIDTH / EXPORT_DPI, 6.75), dpi=EXPORT_DPI, facecolor=colors["background"])
    ax = fig.add_axes([0.055, 0.165, 0.89, 0.67])

    # Thin white lines mark counties. Trim the dashed CBSA lines just inside
    # the silhouette so they do not overprint the coastline and state edge.
    outline = counties.union_all()
    cbsa_edges = cbsas.boundary.intersection(outline.buffer(-1200))
    assert cbsa_edges.length.gt(0).all()
    cbsa_style = {"color": colors["cbsa_edge"], "linewidth": 0.8, "linestyle": (0, (4, 2)), "alpha": 0.76}
    counties.plot(
        ax=ax, column="growth_rate", cmap=cmap, norm=norm,
        edgecolor=colors["county_edge"], linewidth=0.45, zorder=1,
    )
    cbsa_edges.plot(ax=ax, zorder=2, **cbsa_style)
    GeoSeries([outline.boundary], crs=counties.crs).plot(
        ax=ax, color=colors["state_edge"], linewidth=0.6, zorder=3,
    )
    ax.set_axis_off()

    # Pick one county example for each part of the regional comparison.
    selected = counties.set_index("county_geoid")
    for geoid, (label, offset) in settings["labels"].items():
        county = selected.loc[geoid]
        point = county.geometry.representative_point()
        rate = f"{county.growth_rate:+.1%}".replace("-", "−")
        ax.annotate(
            f"{label} {rate}", (point.x, point.y), xytext=offset, textcoords="offset points",
            ha="left" if offset[0] >= 0 else "right", va="center",
            fontsize=8.5, weight="bold", color=colors["text"],
            arrowprops={"arrowstyle": "-", "lw": 0.65, "color": colors["muted"], "shrinkB": 2},
            bbox={"facecolor": colors["background"], "edgecolor": "none", "pad": 1},
            zorder=4,
        )

    # City anchors give familiar names to the dashed metro outlines. Check
    # each anchor against the clipped CBSA before placing its tag.
    tags = settings.get("metro_tags", {})
    if tags:
        lons, lats = zip(*(anchor for _, anchor, _, _ in tags.values()))
        anchors = GeoSeries(points_from_xy(lons, lats), index=list(tags), crs="EPSG:4326").to_crs(counties.crs)
        metros = cbsas.set_index("cbsa_code")
        for code, (label, _, offset, align) in tags.items():
            point = anchors[code]
            assert metros.loc[code, "geometry"].covers(point), f"{label} anchor is outside CBSA {code}"
            ax.annotate(
                label, (point.x, point.y), xytext=offset, textcoords="offset points",
                ha=align, va="center", fontsize=8, color=colors["muted"],
                bbox={"facecolor": colors["background"], "edgecolor": "none", "pad": 1.4},
                arrowprops={"arrowstyle": "-", "lw": 0.5, "color": colors["muted"], "shrinkB": 0},
                zorder=5,
            )

    fig.text(0.045, 0.962, settings["title"], va="top", fontsize=19.5, weight="bold", color=colors["text"])
    fig.text(0.045, 0.845, settings["subtitle"], va="top", fontsize=10.5, color=colors["muted"])
    bar_ax = fig.add_axes([0.047, 0.113, 0.53, 0.017])
    bar = fig.colorbar(
        plt.cm.ScalarMappable(norm=norm, cmap=cmap), cax=bar_ax, orientation="horizontal",
        ticks=settings["ticks"], format=PercentFormatter(xmax=1, decimals=0),
    )
    bar.outline.set_edgecolor(colors["state_edge"])
    bar.outline.set_linewidth(0.45)
    bar.ax.tick_params(labelsize=8.5, length=2, colors=colors["muted"])
    bar.ax.set_title(settings["legend"], loc="left", fontsize=8.7, color=colors["muted"], pad=4)
    fig.legend(
        [Line2D([0], [0], **cbsa_style)], [settings["overlay_label"]],
        loc="center left", bbox_to_anchor=(0.615, 0.117), borderaxespad=0,
        frameon=False, fontsize=8.5, labelcolor=colors["muted"],
    )
    fig.text(0.045, 0.062, settings["source"], va="top", fontsize=8.1, linespacing=1.4, color=colors["muted"])
    return fig


@app.function
def draw_peer_examples(rows, settings):
    colors = settings["colors"]
    fig = plt.figure(figsize=(EXPORT_WIDTH / EXPORT_DPI, 4.1), dpi=EXPORT_DPI, facecolor=colors["background"])
    panels = fig.subplots(1, 2, sharex=True)
    fig.subplots_adjust(left=0.22, right=0.955, bottom=0.245, top=0.66, wspace=0.12)
    groups = settings["peer_groups"]
    positions = range(len(groups))
    for panel, (code, label) in zip(panels, settings["subjects"].items()):
        series = rows.loc[rows["cbsa_code"].eq(code)].set_index("definition").loc[list(groups)]
        panel.axvline(0, color=colors["axis"], linewidth=0.75, zorder=0)
        panel.hlines(positions, series["own_growth"], series["peer_median"], color=colors["axis"], linewidth=2)
        panel.scatter(series["own_growth"], positions, s=41, color=colors["metro"], zorder=3)
        panel.scatter(series["peer_median"], positions, s=36, facecolors=colors["background"],
                      edgecolors=colors["peer"], linewidth=1.25, zorder=3)
        panel.set_title(label, fontsize=10, loc="left", weight="bold", color=colors["text"])
        panel.set(xlim=settings["limits"], ylim=(2.55, -0.55), xticks=settings["ticks"])
        panel.xaxis.set_major_formatter(PercentFormatter(xmax=1, decimals=0))
        panel.tick_params(axis="x", labelsize=8, length=2, colors=colors["muted"])
        panel.tick_params(axis="y", length=0, labelsize=9, labelcolor=colors["muted"])
        for edge in ("top", "left", "right"):
            panel.spines[edge].set_visible(False)
        panel.spines["bottom"].set_color(colors["axis"])
    panels[0].set_yticks(positions, list(groups.values()))
    panels[1].set_yticks([])

    handles = [
        Line2D([], [], marker="o", linestyle="none", color=colors["metro"]),
        Line2D([], [], marker="o", linestyle="none", markerfacecolor=colors["background"],
               markeredgecolor=colors["peer"]),
    ]
    fig.text(0.045, 0.949, settings["title"], va="top", fontsize=19.5, weight="bold", color=colors["text"])
    fig.text(0.045, 0.784, settings["subtitle"], va="top", fontsize=10, color=colors["muted"])
    fig.legend(handles, settings["legend"], loc="center left", bbox_to_anchor=(0.025, 0.171),
               frameon=False, ncols=2, fontsize=8.5, labelcolor=colors["muted"])
    fig.text(0.045, 0.127, settings["source"], va="top", fontsize=7.5, linespacing=1.25, color=colors["muted"])
    return fig


@app.function
def draw_pep_components(rows, settings):
    colors = settings["colors"]
    fig = plt.figure(figsize=(EXPORT_WIDTH / EXPORT_DPI, 8.7), dpi=EXPORT_DPI, facecolor=colors["background"])
    ax = fig.add_axes([0.365, 0.117, 0.59, 0.682])
    parts = settings["parts"]
    ticks, labels = [], []
    row = 0
    for area_type, label in settings["group_labels"].items():
        ticks.append(row)
        labels.append(label)
        # Match the ACS ranking order. Positive and negative component
        # stacks start independently at zero, with a diamond at their net sum.
        group = rows.loc[rows["cbsa_type"].eq(area_type)].sort_values("growth_rate", ascending=False)
        y = range(row + 1, row + 1 + len(group))
        ticks.extend(y)
        labels.extend(group["cbsa_name"].str.split(",").str[0].str.replace("-", "–"))
        shares = group[list(parts)].div(group["pop_a"], axis=0)
        positive = pd.Series(0.0, index=group.index)
        negative = positive.copy()
        for name, (_, color) in parts.items():
            values = shares[name]
            ax.barh(y, values, left=positive.where(values.ge(0), negative), height=0.73,
                    color=color, edgecolor=colors["background"], linewidth=0.3, zorder=2)
            positive += values.clip(lower=0)
            negative += values.clip(upper=0)
        assert positive.le(settings["limits"][1]).all() and negative.ge(settings["limits"][0]).all()
        ax.scatter(group["population_change"] / group["pop_a"], y, marker="D", s=20,
                   color=colors["text"], edgecolors=colors["background"], linewidth=0.65, zorder=3)
        row += len(group) + 2

    ax.set_yticks(ticks, labels, fontsize=8.8, color=colors["text"])
    for tick, label in zip(ax.get_yticklabels(), labels):
        if label in settings["group_labels"].values():
            tick.set_weight("bold")
    ax.set(ylim=(ticks[-1] + 0.75, -0.75), xlim=settings["limits"], xticks=settings["ticks"])
    ax.xaxis.set_major_formatter(PercentFormatter(xmax=1, decimals=0))
    ax.tick_params(axis="y", length=0, pad=7)
    ax.tick_params(axis="x", length=3, labelsize=8.5, colors=colors["muted"])
    ax.axvline(0, color=colors["axis"], linewidth=0.9, zorder=1)
    ax.grid(axis="x", color=colors["axis"], alpha=0.45, linewidth=0.55, zorder=0)
    ax.set_axisbelow(True)
    for edge in ("top", "left", "right"):
        ax.spines[edge].set_visible(False)
    ax.spines["bottom"].set_color(colors["axis"])

    handles = [Patch(facecolor=color, label=label) for label, color in parts.values()]
    handles.append(Line2D([], [], linestyle="none", marker="D", markersize=5,
                          color=colors["text"], label=settings["net_label"]))
    fig.text(0.045, 0.967, settings["title"], va="top", fontsize=19.5, weight="bold", color=colors["text"])
    fig.text(0.045, 0.884, settings["subtitle"], va="top", fontsize=10.2, color=colors["muted"])
    fig.legend(handles=handles, loc="center left", bbox_to_anchor=(0.026, 0.833), frameon=False,
               ncols=3, fontsize=8.5, labelcolor=colors["muted"])
    fig.text(0.045, 0.066, settings["source"], va="top", fontsize=8.1, linespacing=1.4, color=colors["muted"])
    return fig


@app.function
def draw_state_trend(rows, settings):
    colors = settings["colors"]
    fig = plt.figure(figsize=(EXPORT_WIDTH / EXPORT_DPI, 3.8), dpi=EXPORT_DPI, facecolor=colors["background"])
    ax = fig.add_axes([0.092, 0.228, 0.753, 0.49])
    # Give each source segment its own line and label the July 2025 points
    # on the same percentage scale.
    for geography, color in settings["series"].items():
        series = rows.loc[rows["geography"].eq(geography)]
        for _, segment in series.groupby("segment"):
            segment = segment.sort_values("plot_year")
            ax.plot(segment["plot_year"], segment["growth"], color=color, marker="o", markersize=3, linewidth=1.45)
        endpoint = series.loc[series["plot_year"].eq(2025), "growth"].item()
        ax.annotate(f"{geography}\n{endpoint:+.2%}", (2025, endpoint), xytext=(7, 0),
                    textcoords="offset points", ha="left", va="center", color=color, fontsize=8.8)

    ax.axvline(2020, color=colors["muted"], linestyle=(0, (2, 3)), linewidth=0.75, zorder=0)
    ax.annotate(settings["seam_label"], (2020, 1), xycoords=ax.get_xaxis_transform(),
                xytext=(0, 3), textcoords="offset points", ha="center", color=colors["muted"], fontsize=8)
    ax.set(xlim=(2011.85, 2025.15), ylim=(-0.024, 0.098), xticks=settings["ticks"],
           yticks=[-0.02, 0, 0.02, 0.04, 0.06, 0.08])
    ax.yaxis.set_major_formatter(PercentFormatter(xmax=1, decimals=0))
    ax.grid(axis="y", color=colors["axis"], alpha=0.5, linewidth=0.55)
    ax.set_axisbelow(True)
    for edge in ("top", "left", "right"):
        ax.spines[edge].set_visible(False)
    ax.spines["bottom"].set_color(colors["axis"])
    ax.tick_params(axis="both", length=3, labelsize=8.5, colors=colors["muted"])
    fig.text(0.045, 0.952, settings["title"], va="top", fontsize=19.5, weight="bold", color=colors["text"])
    fig.text(0.045, 0.77, settings["subtitle"], va="top", fontsize=10.5, color=colors["muted"])
    fig.text(0.045, 0.13, settings["source"], va="top", fontsize=8.1, linespacing=1.35, color=colors["muted"])
    return fig


@app.function
def save(fig, filename, draft=True):
    # Drafts refresh on every run. Approved exhibits also write a final PNG
    # and SVG. A fixed salt and no date keep the SVG the same between runs.
    folder = DRAFTS_DIR if draft else OUTPUT_DIR
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / filename
    fig.savefig(path, dpi=EXPORT_DPI, facecolor=fig.get_facecolor())
    if not draft:
        with plt.rc_context({"svg.hashsalt": path.stem}):
            fig.savefig(path.with_suffix(".svg"), facecolor=fig.get_facecolor(), metadata={"Date": None})
    return path


if __name__ == "__main__":
    app.run()
