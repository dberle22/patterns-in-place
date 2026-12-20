"""Chart: the 20 most industry-concentrated US metro and micro areas, 2020-2024 ACS.

Reproducible from the public release only:
    python make_chart.py --release-dir path/to/v2026.1 [--out chart.png]

Needs duckdb, pandas and matplotlib. Colors and fonts follow
foundations/visual_library/chart_engine_py/chart_engine/pip_theme.yml.
"""
import argparse
from pathlib import Path

import duckdb
import matplotlib.pyplot as plt
from matplotlib import font_manager

HERE = Path(__file__).parent
COLORS = {
    "Education and health care": "#1B6CA8",  # highlight.strength
    "Manufacturing": "#B07D00",              # quadrant.low_high
}
OTHER = "#A7B4C2"                            # comparison.neutral
TEXT, MUTED, GRID, BG = "#1F2933", "#52606D", "#D9E2EC", "#F7FAFC"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--release-dir", required=True, type=Path)
    ap.add_argument("--out", type=Path, default=HERE / "industry_concentration_top20_2024.png")
    args = ap.parse_args()

    con = duckdb.connect()
    con.execute(f"SET file_search_path = '{args.release_dir.resolve()}'")
    df = con.execute((HERE / "query.sql").read_text()).df()
    median_hhi = float(df["median_hhi_all_cbsas"].iloc[0])

    df = df.iloc[::-1]  # largest at the top
    labels = [f"{n} (micro)" if t == "micro" else n for n, t in zip(df.geo_name, df.cbsa_type_short)]
    colors = [COLORS.get(s, OTHER) for s in df.largest_published_sector]

    installed = {f.name for f in font_manager.fontManager.ttflist}
    plt.rcParams["font.family"] = next((f for f in ("Inter", "Helvetica Neue", "Arial") if f in installed), "sans-serif")
    fig, ax = plt.subplots(figsize=(8, 7.2), dpi=200)
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)

    ax.barh(labels, df.acs_industry_concentration_hhi, color=colors, height=0.72, edgecolor=BG, linewidth=1)
    ax.axvline(median_hhi, color=MUTED, linestyle=(0, (2, 2)), linewidth=1)
    ax.text(median_hhi + 0.003, -1.1, f"Median of all 935 areas: {median_hhi:.3f}",
            color=MUTED, fontsize=8.5, va="center")

    ax.set_xlim(0, 0.38)
    ax.set_ylim(-1.6, len(df) - 0.4)
    ax.xaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(axis="y", length=0, labelsize=9, colors=TEXT)
    ax.tick_params(axis="x", labelsize=8.5, colors=MUTED, length=0)
    ax.set_xlabel("Industry concentration (HHI across 13 ACS industry sectors; higher = less diverse)",
                  fontsize=8.5, color=MUTED, labelpad=8)

    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in COLORS.values()] + [plt.Rectangle((0, 0), 1, 1, color=OTHER)]
    names = ["Education and health care", "Manufacturing", "Professional and scientific"]
    fig.legend(handles, names, loc="upper left", bbox_to_anchor=(0.015, 0.885), ncol=3, frameon=False,
               fontsize=9, labelcolor=TEXT, handlelength=1.2, columnspacing=1.6,
               title="Largest of the 13 sectors", title_fontsize=8.5, alignment="left")

    fig.text(0.02, 0.975, "America's most concentrated local economies are college and hospital towns",
             fontsize=13.5, fontweight="bold", color=TEXT, va="top")
    fig.text(0.02, 0.938, "The 20 most concentrated of 935 metro and micro areas: 13 lean on education and health care,\n"
             "six on manufacturing, and Los Alamos on its national laboratory.", fontsize=10, color=MUTED, va="top")
    fig.text(0.02, 0.012, "Source: Patterns in Place: Metro & Micro Panel v2026.1 (doi.org/10.5281/zenodo.23020706), "
             "from ACS 2020–2024 5-year table C24030.\nHHI is the sum of squared employment shares across 13 sectors.",
             fontsize=7.5, color=MUTED, va="bottom")
    fig.subplots_adjust(left=0.30, right=0.97, top=0.80, bottom=0.13)
    fig.savefig(args.out, facecolor=BG)
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
