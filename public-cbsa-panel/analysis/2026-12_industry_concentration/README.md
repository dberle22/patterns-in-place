# America's most concentrated local economies are college and hospital towns

The first analysis on **Patterns in Place: Metro & Micro Panel v2026.2**
([10.5281/zenodo.25484415](https://doi.org/10.5281/zenodo.25484415)). Every number below comes
from the public release files alone.

![The 20 most industry-concentrated US metro and micro areas](industry_concentration_top20_2024.png)

## Question

Which US metro and micro areas have the least diverse employment, and what are they concentrated in?

## Findings

Industry concentration is the Herfindahl-Hirschman index (HHI) of employment shares across the 13
ACS industry sectors, from the 2020–2024 ACS 5-year estimates (panel year 2024, all 935 CBSAs).
The largest sector is chosen from all 13 published shares.

- **Most of the very concentrated places are college and hospital towns.** Thirteen of the 20
  highest-HHI areas are the 13 areas with the largest education and health care shares in the
  country: 37% to 47% of workers, against a median of 24% across all 935 areas. Ithaca, NY is
  the highest, at 47%.
- **Being led by education and health care is normal; the size of the lead is not.** Education
  and health care is the largest sector in 813 of the 935 areas (87%), including most of the
  least concentrated ones. What sets these 13 apart is a share half again as large as usual.
- **The rest are factory towns.** Manufacturing is the largest sector in 96 areas (10%), but in 6
  of the top 20 and 13 of the top 50. Five of the six are in Indiana, Ohio and Pennsylvania
  (Warsaw, Kendallville and Elkhart-Goshen, IN; Sidney, OH; St. Marys, PA), and the sixth is
  Sturgis, MI. In each, education and health care is second.
- **Los Alamos, NM is in a class of its own.** Professional and scientific services, which
  include the national laboratory, employ 57% of workers. Its HHI of 0.365 is the highest of all
  935 areas, against a median of 0.128.
- **Across all areas, concentration tracks education and health care.** The correlation between
  HHI and the education and health care share is 0.56 (with manufacturing, 0.25).
- **Micro areas are slightly more concentrated than metros**: median HHI 0.130 against 0.126.

## Reproduce

Download the v2026.2 files from Zenodo
([record 25484415](https://zenodo.org/records/25484415)) into one folder and verify them with the
public repo's `scripts/verify_release.py`. Then:

```bash
cd path/to/v2026.2
duckdb -c ".read path/to/query.sql"                        # the top 20 (add -csv to save it)
duckdb -c ".read path/to/largest_sector_counts.sql"        # how often each sector is the largest
python path/to/make_chart.py --release-dir path/to/v2026.2  # the chart; needs duckdb, pandas, matplotlib
```

The queries run on DuckDB 1.x and 2.x. They read only `economics_industry_wide.parquet` and
`cbsa_county_crosswalk.parquet`. Fields used: `acs_industry_concentration_hhi`, the 13
`pct_acs_ind_*` shares, `acs_ind_total_emp`, `geo_id`, `geo_name`, `year` and `cbsa_type_short`.
The correlations and medians by CBSA type in the findings are one-line aggregates over the same
2024 rows (`corr(acs_industry_concentration_hhi, pct_acs_ind_educ_health)`, and `median()` grouped
by `cbsa_type_short`).

## Caveats

- **Education and health care is one ACS sector.** The data cannot separate a university from a
  hospital system; "college and hospital towns" describes the sector, not which employer it is.
- **HHI here measures spread across 13 broad sectors.** It does not see reliance on one employer or
  a narrow industry within a sector. A mining or oil town can score as diverse (Vernal, UT and
  Dickinson, ND are among the least concentrated) because agriculture and mining is one broad
  sector and the rest of its jobs are spread out.
- **ACS 5-year estimates are pooled survey data** from 2020–2024, with sampling error that matters
  most for small micro areas. Rankings near each other (for example, HHI 0.19 against 0.20) should
  not be read as real differences. In the top 20 the largest sector leads the second by at least
  14 percentage points (St. Marys, PA), so the largest-sector labels are not close calls.
- **The study counts residents' jobs, not jobs located in the area.** ACS records workers where
  they live.
- **BEA GDP fields are not used.** The release's BEA GDP industry shares have sparse coverage that
  is still under review, so they are kept out of this analysis.
- **Española, NM 2018** has documented NULLs for the ACS industry fields in v2026.2 (Census
  suppressed the county's estimates). This analysis uses 2024 only and is not affected.
- **Earlier draft.** A first version of this analysis ran on v2026.1, which published 4 of the 13
  shares. The HHI values and top 20 are identical in v2026.2; the 13 shares confirm the largest
  sector of each, and add the base rates above.
