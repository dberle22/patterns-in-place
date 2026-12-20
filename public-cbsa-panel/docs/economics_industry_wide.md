# `economics_industry_wide`

Annual CBSA employment composition from ACS and county-derived real GDP measures from BEA.

| Property | Value |
| --- | --- |
| Grain | One row per CBSA-year |
| Primary key | `geo_level`, `geo_id`, `year` |
| Years | 2012–2024 |
| Table coverage | 928 CBSAs in 2012–2021; 935 in 2022–2024 |
| Required values | All ACS fields are complete within table rows, except one documented CBSA-year (below) |

All share fields are proportions. The 13 `pct_acs_ind_*` shares are the complete ACS C24030
sector family: for each CBSA-year they sum to 1, and their squares sum to
`acs_industry_concentration_hhi`, within floating-point rounding. v2026.1 published four of them
(manufacturing, professional, education/health and arts/accommodation/food); v2026.2 adds the
other nine. BEA fields are optional: use their non-null coverage, not the
table row count, as the denominator for analysis.

| Column | Type | Definition and upstream variable | Null behavior |
| --- | --- | --- | --- |
| `geo_level` | text | Geography level; always `cbsa`. | Never null. |
| `geo_id` | text | Five-digit CBSA code. | Never null. |
| `geo_name` | text | CBSA name. | Never null. |
| `year` | integer | ACS five-year end year and BEA annual year. | Never null. |
| `acs_ind_total_emp` | number | ACS 5-year C24030 `C24030_001`: civilian employed population age 16+. | Null only for Española, NM 2018 ([exception](#documented-exception-española-nm-2018)). |
| `pct_acs_ind_ag_mining` | number | Share employed in agriculture, forestry, fishing and hunting, and mining: `(C24030_003 + C24030_030) / C24030_001`. | Null only for Española, NM 2018 ([exception](#documented-exception-española-nm-2018)). |
| `pct_acs_ind_construction` | number | Share employed in construction: `(C24030_006 + C24030_033) / C24030_001`. | Null only for Española, NM 2018 ([exception](#documented-exception-española-nm-2018)). |
| `pct_acs_ind_manufacturing` | number | Share employed in manufacturing: `(C24030_007 + C24030_034) / C24030_001`. | Null only for Española, NM 2018 ([exception](#documented-exception-española-nm-2018)). |
| `pct_acs_ind_wholesale` | number | Share employed in wholesale trade: `(C24030_008 + C24030_035) / C24030_001`. | Null only for Española, NM 2018 ([exception](#documented-exception-española-nm-2018)). |
| `pct_acs_ind_retail` | number | Share employed in retail trade: `(C24030_009 + C24030_036) / C24030_001`. | Null only for Española, NM 2018 ([exception](#documented-exception-española-nm-2018)). |
| `pct_acs_ind_transport_util` | number | Share employed in transportation and warehousing, and utilities: `(C24030_010 + C24030_037) / C24030_001`. | Null only for Española, NM 2018 ([exception](#documented-exception-española-nm-2018)). |
| `pct_acs_ind_information` | number | Share employed in information: `(C24030_013 + C24030_040) / C24030_001`. | Null only for Española, NM 2018 ([exception](#documented-exception-española-nm-2018)). |
| `pct_acs_ind_finance_real` | number | Share employed in finance and insurance, and real estate and rental and leasing: `(C24030_014 + C24030_041) / C24030_001`. | Null only for Española, NM 2018 ([exception](#documented-exception-española-nm-2018)). |
| `pct_acs_ind_professional` | number | Share employed in professional, scientific, and management, and administrative and waste management services: `(C24030_017 + C24030_044) / C24030_001`. | Null only for Española, NM 2018 ([exception](#documented-exception-española-nm-2018)). |
| `pct_acs_ind_educ_health` | number | Share employed in educational services, and health care and social assistance: `(C24030_021 + C24030_048) / C24030_001`. | Null only for Española, NM 2018 ([exception](#documented-exception-española-nm-2018)). |
| `pct_acs_ind_arts_accomm_food` | number | Share employed in arts, entertainment, and recreation, and accommodation and food services: `(C24030_024 + C24030_051) / C24030_001`. | Null only for Española, NM 2018 ([exception](#documented-exception-española-nm-2018)). |
| `pct_acs_ind_other_services` | number | Share employed in other services, except public administration: `(C24030_027 + C24030_054) / C24030_001`. | Null only for Española, NM 2018 ([exception](#documented-exception-española-nm-2018)). |
| `pct_acs_ind_public_admin` | number | Share employed in public administration: `(C24030_028 + C24030_055) / C24030_001`. | Null only for Española, NM 2018 ([exception](#documented-exception-española-nm-2018)). |
| `acs_industry_concentration_hhi` | number | Herfindahl-Hirschman index of ACS employment: the sum of the 13 squared `pct_acs_ind_*` shares above. Ranges from 1/13 (even spread) to 1 (one sector). | Null only for Española, NM 2018 ([exception](#documented-exception-española-nm-2018)). |
| `bea_real_gdp_total` | number | BEA CAGDP9 line 1, real GDP in chained dollars, summed across member counties. | Null for 15 CBSAs annually. |
| `pct_bea_real_gdp_manufacturing` | number | BEA CAGDP9 line 12 divided by line 1 after county aggregation. | Null where either required component is unavailable; 788–840 CBSAs annually. |
| `pct_bea_real_gdp_professional` | number | BEA CAGDP9 lines 60, 64, and 65 summed, then divided by line 1 after county aggregation. | Null where any required component is unavailable; 334–471 CBSAs annually. |
| `pct_bea_real_gdp_edu_health` | number | BEA CAGDP9 line 68 divided by line 1 after county aggregation. | Null where either required component is unavailable; 671–801 CBSAs annually. |

## Documented exception: Española, NM 2018

For CBSA `21580` (Española, NM, whose only county is Rio Arriba County, NM, `35039`) in 2018,
`acs_ind_total_emp`, the 13 `pct_acs_ind_*` shares and `acs_industry_concentration_hhi` are NULL. Census suppressed the 2014–2018 ACS 5-year income, earnings, labor force and
employment estimates for Rio Arriba County after a data collection error
([ACS errata note 125](https://www.census.gov/programs-surveys/acs/technical-documentation/errata/125.html)); a data.census.gov lookup on 2026-12-20 confirmed that
`C24030` and `B19013` have no 2018 values for the county, while 2017 and 2019 do. The row is
kept so the panel stays balanced, and the other fields in it are real estimates.

v2026.1 published these cells as NaN (with `acs_ind_total_emp` as 0), despite documenting them as never null. From
v2026.2 they are NULL, and the release build fails on any other NaN or infinite value.

`pct_bea_real_gdp_professional` and `pct_bea_real_gdp_edu_health` are released for transparent
reuse, but are not appropriate headline fields until their sparse coverage receives the planned
review. BEA GDP industry HHI is not in v2026.1.

```sql
SELECT year,
       count(*) FILTER (WHERE pct_bea_real_gdp_professional IS NOT NULL) AS professional_coverage
FROM economics_industry_wide
GROUP BY year
ORDER BY year;
```
