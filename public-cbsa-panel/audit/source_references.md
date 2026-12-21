# Source References for v2026.1

This file records the authoritative public references used to turn the lineage ledger into release documentation. `manifest.json` will additionally record the exact source retrieval/vintage used for each released version.

| Source family | Release citation/reference | v2026.1 use |
| --- | --- | --- |
| CBSA delineation | [OMB Bulletin No. 23-01](https://www.whitehouse.gov/wp-content/uploads/2023/07/OMB-Bulletin-23-01.pdf) | Current static county-to-CBSA memberships, CBSA type, and central/outlying designation. |
| ACS 5-year | [American Community Survey 5-Year Data](https://www.census.gov/data/developers/data-sets/acs-5year.html) | `B25064`, `B25077`, `B19013`, and `C24030` estimates. The release year is the end year of each five-year window. |
| BEA Regional GDP | [BEA API table reference](https://apps.bea.gov/api/_pdf/bea_web_service_api_user_guide.pdf) | `CAGDP9`: real GDP by county and metropolitan area. |
| BEA Regional Price Parities | [BEA Regional Price Parities](https://www.bea.gov/data/prices-inflation/regional-price-parities-state-and-metro-area) | `MARPP`: real per-capita income, all-items RPP, and price deflator. |
| HUD Fair Market Rents | [HUD Fair Market Rents documentation](https://www.huduser.gov/portal/datasets/fmr.html) | FY2012–FY2024 county FMR inputs, used to calculate population-weighted CBSA two-bedroom FMR. |

## ACS C24030 industry sectors

`C24030` (Sex by Industry for the Civilian Employed Population 16 Years and Over) reports each
sector once for men and once for women. Each public share adds the two lines and divides by
`C24030_001`. The mapping is defined in `foundations/etl/staging/get_acs_labor.R`; shares are
computed in `foundations/etl/silver/acs_labor_silver.R` and published unchanged by
`foundations/etl/gold/gold_economy_industry.sql`. v2026.1 published four of these shares;
v2026.2 publishes all thirteen.

| Public field | Sector | Male line | Female line | First published |
| --- | --- | --- | --- | --- |
| `pct_acs_ind_ag_mining` | Agriculture, forestry, fishing and hunting, and mining | `C24030_003` | `C24030_030` | v2026.2 |
| `pct_acs_ind_construction` | Construction | `C24030_006` | `C24030_033` | v2026.2 |
| `pct_acs_ind_manufacturing` | Manufacturing | `C24030_007` | `C24030_034` | v2026.1 |
| `pct_acs_ind_wholesale` | Wholesale trade | `C24030_008` | `C24030_035` | v2026.2 |
| `pct_acs_ind_retail` | Retail trade | `C24030_009` | `C24030_036` | v2026.2 |
| `pct_acs_ind_transport_util` | Transportation and warehousing, and utilities | `C24030_010` | `C24030_037` | v2026.2 |
| `pct_acs_ind_information` | Information | `C24030_013` | `C24030_040` | v2026.2 |
| `pct_acs_ind_finance_real` | Finance and insurance, and real estate and rental and leasing | `C24030_014` | `C24030_041` | v2026.2 |
| `pct_acs_ind_professional` | Professional, scientific, and management, and administrative and waste management services | `C24030_017` | `C24030_044` | v2026.1 |
| `pct_acs_ind_educ_health` | Educational services, and health care and social assistance | `C24030_021` | `C24030_048` | v2026.1 |
| `pct_acs_ind_arts_accomm_food` | Arts, entertainment, and recreation, and accommodation and food services | `C24030_024` | `C24030_051` | v2026.1 |
| `pct_acs_ind_other_services` | Other services, except public administration | `C24030_027` | `C24030_054` | v2026.2 |
| `pct_acs_ind_public_admin` | Public administration | `C24030_028` | `C24030_055` | v2026.2 |

`acs_industry_concentration_hhi` is the sum of the thirteen squared shares in every version.

## Versioning rule

The links above identify source families, not a substitute for a release-specific vintage. Before v2026.1 is published, record the retrieved-file URL or API request, provider release date, and retrieval date in the release `manifest.json` for every source family. A newer upstream release does not silently replace values in a published version.
