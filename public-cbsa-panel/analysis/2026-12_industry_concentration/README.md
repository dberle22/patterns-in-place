# America's most concentrated local economies are college and hospital towns

The first analysis on **Patterns in Place: Metro & Micro Panel v2026.1**
([10.5281/zenodo.23020706](https://doi.org/10.5281/zenodo.23020706)). Every number below comes
from the public release files alone.

![The 20 most industry-concentrated US metro and micro areas](industry_concentration_top20_2024.png)

## Question

Which US metro and micro areas have the least diverse employment, and what are they concentrated in?

## Findings

Industry concentration is the Herfindahl-Hirschman index (HHI) of employment shares across the 13
ACS industry sectors, from the 2020–2024 ACS 5-year estimates (panel year 2024, all 935 CBSAs).

- **Most of the very concentrated places are college and hospital towns.** Of the 20 highest-HHI
  areas, 13 have education and health care as their largest sector. Of the top 50, 36 do. In
  Ithaca, NY, education and health care employs 47% of workers. The median across all 935 areas is 24%.
- **The rest are factory towns.** Six of the top 20 have manufacturing as their largest sector.
  Five of them are in Indiana, Ohio and Pennsylvania (Warsaw, Kendallville and Elkhart-Goshen, IN;
  Sidney, OH; St. Marys, PA), and the sixth is Sturgis, MI.
- **Los Alamos, NM is in a class of its own.** Professional and scientific services, which
  include the national laboratory, employ 57% of workers. Its HHI of 0.365 is the highest of all
  935 areas, against a median of 0.128.
- **Across all areas, concentration tracks education and health care.** The correlation between
  HHI and the education and health care share is 0.56 (with manufacturing, 0.25).
- **Micro areas are slightly more concentrated than metros**: median HHI 0.130 against 0.126.

## Reproduce

Download the v2026.1 files from Zenodo into one folder and verify them with the public repo's
`scripts/verify_release.py`. Then:

```bash
cd path/to/v2026.1
duckdb -c ".read path/to/query.sql"                       # the table, also saved as top20_2024.csv
python path/to/make_chart.py --release-dir path/to/v2026.1  # the chart; needs duckdb, pandas, matplotlib
```

[`query.sql`](query.sql) reads only `economics_industry_wide.parquet` and
`cbsa_county_crosswalk.parquet`. Fields used: `acs_industry_concentration_hhi`,
`pct_acs_ind_educ_health`, `pct_acs_ind_manufacturing`, `pct_acs_ind_professional`,
`pct_acs_ind_arts_accomm_food`, `acs_ind_total_emp`, `cbsa_type_short`.

## Caveats

- **"Largest sector" is checked against all 13 sectors.** The release publishes four of the 13
  sector shares. For each of the top 20, the largest published share is bigger than any
  unpublished share can be, given the HHI. The smallest margin is 18 percentage points.
- **HHI here measures spread across 13 broad sectors.** It does not see reliance on one employer or
  a narrow industry within a sector. A mining or oil town can score as diverse (Odessa, TX and
  Vernal, UT are among the least concentrated) because agriculture and mining is one broad sector
  and the rest of its jobs are spread out.
- **ACS 5-year estimates are pooled survey data** from 2020–2024, with sampling error that matters
  most for small micro areas. Rankings near each other (for example, HHI 0.19 against 0.20) should
  not be read as real differences.
- **The study counts residents' jobs, not jobs located in the area.** ACS records workers where
  they live.
- **Known data issue:** in v2026.1, Española, NM (CBSA 21580) has `NaN` instead of values for 2018
  in the ACS employment fields and in `median_hh_income` and the ratios built from it. This
  analysis uses 2024 only and is not affected.
