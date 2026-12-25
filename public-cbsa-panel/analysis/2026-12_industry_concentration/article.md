# America's least diverse local economies are college and hospital towns

*Plus a cluster of factory towns, and one national laboratory. A first look at a new open dataset
of every US metro and micro area.*

<!-- Substack draft for Dan's edit. Image: industry_concentration_top20_2024.png in this folder.
     Every number reproduces from Metro & Micro Panel v2026.2; see README.md in this folder. -->

Some places run on one thing. Ask anyone in Ithaca what the town does and they will say Cornell.
Ask in Rochester, Minnesota and they will say the Mayo Clinic. Those answers feel obvious, but how
unusual are these places, really, and who else is like them?

To find out, I measured how concentrated employment is in each of the 935 US metropolitan and
micropolitan areas, using the Census Bureau's American Community Survey for 2020–2024. The
survey sorts every worker into one of 13 broad industries, from construction and retail to
education and health care. An area where jobs are spread evenly across all 13 scores low. An area
where one industry dominates scores high. (The measure is the Herfindahl-Hirschman index, the
same one antitrust economists use for market concentration: square each industry's share of
workers and add them up.)

![The 20 most industry-concentrated US metro and micro areas](industry_concentration_top20_2024.png)

## College and hospital towns, but not for the reason you'd think

Thirteen of the 20 most concentrated areas lean on education and health care: Ithaca, State
College, Champaign-Urbana, Ann Arbor, Iowa City and Rochester among them. In these places the
sector employs 37% to 47% of workers. In the typical area it's 24%.

Here's the twist. Education and health care is the largest industry almost everywhere: in 813 of
the 935 areas, or 87%. Schools and hospitals are in every town. So leading with them isn't what
makes these places unusual. The size of the lead is. These 13 aren't a random sample of
education-led towns. They are the 13 areas with the highest education and health care shares in
the country, every one of them.

## The other group: factory towns

The second pattern is easier to miss. Manufacturing is the largest industry in only 96 areas,
about one in ten. But it leads in 6 of the 20 most concentrated, and 13 of the top 50.

Five of the six are in Indiana, Ohio and Pennsylvania: Warsaw, Kendallville and Elkhart-Goshen
in Indiana, Sidney in Ohio and St. Marys in Pennsylvania. The sixth is Sturgis,
Michigan. In Warsaw, 39% of workers are in manufacturing, against about 11% in the typical area.
In every one of these six, education and health care comes second.

So by count, education-led areas are actually *under*-represented at the top (65% of the top 20
against 87% overall), and manufacturing towns are about three times over-represented (30% against 10%).

## And then there's Los Alamos

Los Alamos, New Mexico is in a class of its own. Professional and scientific services, the
category that includes the national laboratory, employ 57% of its workers. No other area comes
close: its concentration score is 0.365, against 0.255 for second-place Ithaca and 0.128 for the
typical area.

## What this measure can't see

Two cautions before reading too much into the list.

First, 13 industries is a coarse grid. Education and health care is one category, so the data
can't tell a university town from a hospital town. And the measure can't see reliance on a single
employer or a narrow specialty inside a broad industry. Oil and mining towns such as Vernal, Utah
and Dickinson, North Dakota actually rank among the *least* concentrated, because "agriculture
and mining" is one broad category and the rest of their jobs are spread out.

Second, these are survey estimates pooled over five years. Small micro areas carry real sampling
error, so a score of 0.19 against 0.20 isn't a meaningful difference. The two groups show up
the same way in the top 50, but the exact ranks are not precise. The survey also counts workers where they live, not where they
work.

## The data, and how to check it

This is the first analysis on [Patterns in Place: Metro & Micro Panel](https://doi.org/10.5281/zenodo.25484415),
a free dataset I've published of annual employment, industry and housing-affordability measures
for every current US metro and micro area, 2012–2024. It's a set of Parquet files and one DuckDB
database on Zenodo, under CC BY 4.0.

You can reproduce the top of this list in a minute with the free
[DuckDB](https://duckdb.org/docs/installation/) command line:

```sh
curl -LO https://zenodo.org/records/25484415/files/economics_industry_wide.parquet
duckdb
```

```sql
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

The full queries, chart code and caveats are
[on GitHub](https://github.com/dberle22/patterns-in-place/tree/main/public-cbsa-panel/analysis/2026-12_industry_concentration).
If you use the data, I'd like to hear what you find.

*Source: Patterns in Place: Metro & Micro Panel v2026.2
([doi.org/10.5281/zenodo.25484415](https://doi.org/10.5281/zenodo.25484415)), from American
Community Survey 2020–2024 5-year table C24030.*
