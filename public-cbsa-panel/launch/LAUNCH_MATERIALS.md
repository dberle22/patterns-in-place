# Launch materials: Metro & Micro Panel v2026.2

Status: draft for Dan's edit (pip-17). Nothing here has been posted. Posting steps are in
[POSTING_CHECKLIST.md](POSTING_CHECKLIST.md).

Every number below reproduces from the published v2026.2 files (Zenodo record 25484415): the
findings from [the analysis](../analysis/2026-12_industry_concentration/README.md) and its two
queries, the table from [quickstart.sql](quickstart.sql). None of the copy offers a hosted or remote
query endpoint; readers download the files.

Links used throughout:

- Analysis: `<ANALYSIS_URL>` (Dan fills in once published)
- Data: https://zenodo.org/records/25484415 · DOI https://doi.org/10.5281/zenodo.25484415
- Docs and code: https://github.com/dberle22/metro_micro_panel

## Dataset description (100 words)

> Patterns in Place: Metro & Micro Panel is a free annual panel of current US metropolitan and
> micropolitan statistical areas, 2012–2024: 935 CBSAs from 2022, 928 before. It has three tables: a county-to-CBSA
> crosswalk on the 2023 OMB delineation; employment across all 13 ACS industry sectors, with a
> concentration index and county-derived BEA real GDP; and housing affordability from the ACS and
> HUD Fair Market Rents. Every column names its source variable, and a coverage report lists every
> missing value. Version v2026.2 is on Zenodo as Parquet files plus one DuckDB database, under
> CC BY 4.0, with a DOI: 10.5281/zenodo.25484415.

## Quickstart (tested)

Needs only the [DuckDB CLI](https://duckdb.org/docs/installation/). Paste into a terminal:

```sh
mkdir pip-panel && cd pip-panel
curl -LO https://zenodo.org/records/25484415/files/economics_industry_wide.parquet
duckdb
```

Then paste at the `D` prompt:

```sql
-- The 10 US metro and micro areas with the least diverse employment (ACS 2020-2024).
-- acs_industry_concentration_hhi: 1/13 = jobs spread evenly across 13 sectors, 1 = one sector.
SELECT geo_name,
       round(acs_industry_concentration_hhi, 3)   AS concentration_hhi,
       round(100 * pct_acs_ind_educ_health, 1)    AS pct_educ_health,
       round(100 * pct_acs_ind_manufacturing, 1)  AS pct_manufacturing,
       round(100 * pct_acs_ind_professional, 1)   AS pct_professional
FROM 'economics_industry_wide.parquet'
WHERE year = 2024
ORDER BY acs_industry_concentration_hhi DESC
LIMIT 10;
```

Tested on 2026-12-22 in an empty folder holding only the file downloaded with the `curl` line
above (md5 matches the Zenodo record): DuckDB CLI 2.0.1, and DuckDB 1.0.0 and 1.4.1 (Python),
all returning the same 10 rows.

## Rows returned (for social)

Paste as a code block, or screenshot it from a terminal:

```text
┌───────────────────┬───────────────────┬─────────────────┬───────────────────┬──────────────────┐
│     geo_name      │ concentration_hhi │ pct_educ_health │ pct_manufacturing │ pct_professional │
│      varchar      │      double       │     double      │      double       │      double      │
├───────────────────┼───────────────────┼─────────────────┼───────────────────┼──────────────────┤
│ Los Alamos, NM    │             0.365 │            19.0 │               1.5 │             56.6 │
│ Ithaca, NY        │             0.255 │            46.6 │               5.9 │             12.1 │
│ Rochester, MN     │             0.227 │            44.0 │               8.5 │              7.1 │
│ State College, PA │             0.209 │            40.8 │               6.8 │              7.7 │
│ Warsaw, IN        │             0.204 │            16.4 │              39.1 │              5.9 │
│ Lewisburg, PA     │             0.203 │            40.3 │              10.5 │              5.8 │
│ Kendallville, IN  │             0.202 │            16.1 │              39.0 │              5.0 │
│ Laramie, WY       │             0.202 │            40.5 │               4.5 │              8.1 │
│ Athens, OH        │             0.201 │            39.1 │               8.9 │              6.2 │
│ St. Marys, PA     │             0.197 │            21.7 │              35.8 │              3.3 │
└───────────────────┴───────────────────┴─────────────────┴───────────────────┴──────────────────┘
  10 rows                                                                              5 columns
```

## Data Is Plural

Submit through the newsletter's suggestion form. One paragraph, third person:

> **Metro economies.** The Patterns in Place Metro & Micro Panel compiles annual employment,
> industry-mix and housing-affordability measures for the 935 current US metropolitan and
> micropolitan areas, 2012–2024 (928 before 2022), from the American Community Survey, BEA county GDP and HUD Fair
> Market Rents, plus the county-to-metro crosswalk used to build them. It includes shares for all
> 13 ACS industry sectors and an industry-concentration index; a first analysis finds the least
> diverse local economies are mostly college-and-hospital towns and Rust Belt factory towns.
> Parquet and DuckDB files, CC BY 4.0. https://zenodo.org/records/25484415

## NICAR-L

Plain text, no attachments. Subject: **New public dataset: annual panel of all 935 US metro and
micro areas (ACS industry mix, affordability), 2012-2024**

```text
Hi all,

I've published a free annual panel of current US metro and micro areas, 2012-2024 (935 CBSAs
from 2022, 928 before), built county-first through one 2023 OMB county-to-CBSA crosswalk.

Three tables:
- cbsa_county_crosswalk: county-to-CBSA membership (OMB 2023)
- economics_industry_wide: employment shares for all 13 ACS industry sectors, an industry
  concentration index (HHI), and county-derived BEA real GDP
- affordability_wide: median rent, home value and household income from the ACS, the ratios
  between them, and HUD two-bedroom Fair Market Rents

Files are Parquet plus a single DuckDB database, CC BY 4.0, with a DOI:
https://zenodo.org/records/25484415
Column definitions, source variables and a coverage report: https://github.com/dberle22/metro_micro_panel

To try it, download one file and query it with the DuckDB CLI:

  curl -LO https://zenodo.org/records/25484415/files/economics_industry_wide.parquet
  duckdb

  SELECT geo_name,
         round(acs_industry_concentration_hhi, 3)   AS concentration_hhi,
         round(100 * pct_acs_ind_educ_health, 1)    AS pct_educ_health,
         round(100 * pct_acs_ind_manufacturing, 1)  AS pct_manufacturing,
         round(100 * pct_acs_ind_professional, 1)   AS pct_professional
  FROM 'economics_industry_wide.parquet'
  WHERE year = 2024
  ORDER BY acs_industry_concentration_hhi DESC
  LIMIT 10;

That returns the 10 areas with the least diverse employment: Los Alamos (57% professional and
scientific services), then college towns like Ithaca and State College, and Indiana factory
towns like Warsaw and Kendallville. A short write-up: <ANALYSIS_URL>

Caveats worth knowing: ACS values are 5-year estimates, so adjacent years overlap; the BEA
GDP-by-industry shares have patchy coverage (the coverage report has counts); Espanola, NM has
no 2018 ACS income or employment values because Census suppressed them.

I'd especially like to hear where the documentation is unclear or wrong.

Dan Berle
```

## X (finding-led thread)

Each post fits X's 280-character limit, counting each link as 23 characters as X does.
The same thread goes to Bluesky later, once Chart a Day posts are running there. Attach the chart
(`analysis/2026-12_industry_concentration/industry_concentration_top20_2024.png`) to post 1,
with alt text below.

1. > Which US local economies are the least diverse? Of the 20 most concentrated of 935 metro and
   > micro areas, 13 are college and hospital towns, where education and health care employs
   > 37–47% of workers. The national median is 24%. 🧵

2. > Twist: education and health care is the largest sector almost everywhere, in 87% of areas.
   > What sets Ithaca, Rochester MN and State College apart isn't that it leads, it's how far.
   > These 13 have the highest shares in the country.

3. > The other over-represented group: factory towns. Manufacturing is the largest sector in only
   > 10% of areas but 6 of the top 20, five of them in Indiana, Ohio and Pennsylvania. Warsaw, IN:
   > 39% of workers in manufacturing.

4. > And then Los Alamos, NM, in a class of its own: 57% of workers in professional and scientific
   > services, which include the national lab. Its concentration index is 0.365; the median area
   > is 0.128.

5. > Method and caveats: <ANALYSIS_URL>
   > Data: a free panel of 935 US metro and micro areas, 2012–2024, as Parquet and DuckDB
   > files. One download and one DuckDB query reproduce the top of this list.
   > https://doi.org/10.5281/zenodo.25484415

Alt text for the chart:

> Horizontal bar chart of the 20 US metro and micro areas with the highest industry concentration
> (HHI across 13 ACS sectors, 2020–2024). Los Alamos, NM is highest at 0.365, led by professional
> and scientific services. Thirteen bars, including Ithaca, Rochester MN and State College, are led
> by education and health care; six, including Warsaw and Kendallville IN, by manufacturing. All
> are well above the median of 0.128.

## Cloud-Native Geospatial Forum

The plan calls for a separate crosswalk and Parquet architecture write-up for this forum. That
piece isn't written; this is the short introductory post that would accompany or precede it.

> **A county-first CBSA panel as Parquet + DuckDB, with a static crosswalk as the spine**
>
> I've published an open annual panel of the 935 current US metro and micro areas (2012–2024). The
> design choice that might interest this group: everything is built from counties and rolled up
> through one static county-to-CBSA crosswalk on the 2023 OMB delineation, so an area means the same
> set of counties in every year. The crosswalk ships as its own table (1,915 county memberships),
> so you can join county-level data of your own to the same definitions.
>
> The release is three ZSTD-compressed Parquet files plus a single DuckDB database with the same
> tables, a manifest with checksums, and a coverage report, on Zenodo under CC BY 4.0
> (https://doi.org/10.5281/zenodo.25484415). There's no geometry in this release; join on
> five-digit county or CBSA codes to the Census TIGER/Line boundaries.
>
> I'd welcome feedback on the layout, and on what would make it more useful to geospatial workflows.
> Docs: https://github.com/dberle22/metro_micro_panel

## LinkedIn (hold until there is a usage story)

The plan holds this post until someone has used the data. Draft with a placeholder:

> I've published a free dataset: an annual panel of the 935 current US metro and micro areas,
> 2012–2024, covering industry mix and housing affordability.
>
> `<USAGE STORY: who used it, for what, one sentence>`
>
> Three choices did most of the work:
>
> 1. **County-first.** Every measure is built from counties and rolled up through one 2023
>    county-to-metro crosswalk, so "Elkhart-Goshen, IN" means the same counties in 2012 and 2024.
> 2. **Documented gaps instead of silent ones.** Every column names its Census, BEA or HUD source
>    variable, and a coverage report counts every missing value. When Census suppressed one
>    county's 2018 estimates, the release publishes documented NULLs rather than a zero.
> 3. **Releases that can be compared.** Each version is a new, immutable Zenodo record with a DOI.
>    Before publishing, the build compares itself with the last release, and nothing ships without
>    a recorded review of the differences.
>
> The first analysis on it found that America's least diverse local economies are mostly college
> and hospital towns, plus a cluster of factory towns in Indiana, Ohio, Pennsylvania and Michigan: <ANALYSIS_URL>
>
> Data: https://doi.org/10.5281/zenodo.25484415
