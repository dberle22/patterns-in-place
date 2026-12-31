"""Read the growth series once for the exploration and print notebooks."""

from pathlib import Path

import geopandas as gpd
import shapely

HERE = Path(__file__).resolve().parent
ISSUES = HERE.parents[2]
FOUNDATIONS = ISSUES.parents[1] / "foundations"
SQL_DIR = HERE / "sql"
SEED = FOUNDATIONS / "etl" / "reference" / "ny_county_regions.csv"
YEAR_A, YEAR_B = 2014, 2024
DOWNSTATE = "downstate_core"
INTRO_SQL = ISSUES / "ny_state" / "primer" / "series_intro" / "sql"
# Match the Series Intro's New York Lambert conformal conic projection.
NY_CRS = "+proj=lcc +lat_1=40.5 +lat_2=44.5 +lat_0=42 +lon_0=-75.8 +datum=NAD83 +units=m +no_defs"


def render_sql(path: Path, **params):
    # The query templates take year, seed path and seed column parameters.
    sql = path.read_text()
    for name, value in params.items():
        sql = sql.replace(f"__{name.upper()}__", str(value).replace("'", "''"))
    return sql


def run_sql(con, path: Path, **params):
    return con.sql(render_sql(path, **params)).df()


def load_growth(con):
    # Both notebooks use the same endpoints, full-CBSA rollup and Downstate
    # definition. The national cohort includes Puerto Rico and requires both endpoints.
    years = {"year_a": YEAR_A, "year_b": YEAR_B}
    ny_growth = run_sql(con, SQL_DIR / "growth_cbsa.sql", **years)
    national = run_sql(con, SQL_DIR / "growth_national_cbsa.sql", **years)
    benchmarks = run_sql(
        con, SQL_DIR / "growth_benchmarks.sql", downstate=DOWNSTATE, seed_path=SEED, **years,
    )
    national_metros = national.query("cbsa_type == 'metro'")
    metro_median = national_metros["growth_rate"].median()
    return ny_growth, national, benchmarks, national_metros, metro_median


def read_growth_geometry(con, sql_name):
    # Use the Intro's shoreline-clipped display geometry in both notebooks.
    rows = run_sql(con, INTRO_SQL / sql_name)
    geometry = shapely.from_wkb(rows.pop("geom_wkb").map(bytes))
    return gpd.GeoDataFrame(rows, geometry=geometry, crs="EPSG:4269").to_crs(NY_CRS)


def load_growth_maps(con, ny_growth):
    county_growth = run_sql(
        con, SQL_DIR / "growth_county.sql", year_a=YEAR_A, year_b=YEAR_B,
        downstate=DOWNSTATE, seed_path=SEED,
    )
    county_shapes = read_growth_geometry(con, "ny_counties.sql")
    cbsa_shapes = read_growth_geometry(con, "ny_cbsas.sql")
    assert set(county_shapes["county_geoid"]) == set(county_growth["county_geoid"])
    assert set(cbsa_shapes["cbsa_code"]) == set(ny_growth["cbsa_code"])
    county_map = county_shapes[["county_geoid", "geometry"]].merge(
        county_growth, on="county_geoid", validate="one_to_one",
    )
    # Clip the display layer after joining the full-CBSA rates. A zero buffer
    # keeps the polygonal area of coastal intersections and one row per CBSA.
    cbsa_map = cbsa_shapes[["cbsa_code", "geometry"]].merge(
        ny_growth[["cbsa_code", "cbsa_name", "growth_rate"]],
        on="cbsa_code", validate="one_to_one",
    ).clip(county_map.union_all())
    cbsa_map = cbsa_map.set_geometry(cbsa_map.geometry.buffer(0))
    return cbsa_map, county_growth, county_map


def drawable_count(areas):
    # Count matched shapes that still have area after any display clipping.
    return int((areas.geometry.is_valid & areas.geometry.area.gt(0) & areas["growth_rate"].notna()).sum())


def load_peer_gaps(con, national):
    # The query reads the governed peer marts and the shared ACS cohort in
    # the same connection, using the national result as a local relation.
    return con.from_df(national).query(
        "national_growth", (SQL_DIR / "growth_peer_gap.sql").read_text(),
    ).df()


def load_pep_annual(con):
    return run_sql(con, SQL_DIR / "growth_annual.sql", downstate=DOWNSTATE, seed_path=SEED)


def sum_pep_components(con, annual, start, end):
    # The annual relation is the shared source for membership and vintage
    # rules. The component query accounts for the 2020 revision separately.
    return con.from_df(annual).query(
        "pep_annual", render_sql(SQL_DIR / "growth_components.sql", start=start, end=end),
    ).df()
