# Staging Sources

This file tracks where each staging script gets its data and what is needed to refresh it inside the monorepo ETL.

| Script | Source type | Notes |
|---|---|---|
| `get_acs_*.R` | API (`tidycensus`) | Census API key required for refreshes |
| `get_bea.R` | API (`bea.R`) | BEA API key required |
| `get_bea_cainc5n.R` | API (`bea.R`) | Dedicated BEA Regional `CAINC5N` pull; BEA API key required; current path checkpoints one line-code pull at a time to manage throttling |
| `get_bls_laus.R` | API | BLS API key required |
| `get_bls_oews.R` | XLSX ZIP download | BLS OEWS annual state and metro/nonmetro spreadsheet ZIPs linked from `https://www.bls.gov/oes/tables.htm`; no API key required; current first pass stages state, territory, metro, and nonmetro cross-industry rows from the live `2025` workbooks |
| `get_bls_qcew.R` | CSV download | BLS QCEW annual singlefile ZIP files, with titles backfilled from local metadata; no API key required |
| `get_bfs.R` | XLSX download | Census BFS annual county workbook (`bfs_county_apps_annual.xlsx`); county business applications only in the verified first-pass source |
| `get_bps.R` | CSV download | Census Building Permits Survey |
| `get_cbp.R` | ZIP download with delimited text file | Census CBP county annual ZIP (`cbp23co.zip` in the current release) containing a quoted comma-delimited `.txt` file; county is the first-pass ingest path |
| `get_epa_aqi.R` | CSV download | EPA AirData annual AQI ZIP files by county and CBSA; no API key required |
| `get_epa_sld.R` | ZIP / geodatabase or tabular download | EPA Smart Location Database bulk download plus ArcGIS REST fallback; no API key required |
| `get_ejscreen.R` | Archived CSV download | Archived EJScreen block-group snapshot; public EPA delivery discontinued on 2025-02-05, so pin exact archive source when implemented |
| `get_fema_nri.R` | CSV download | FEMA National Risk Index county and tract ZIP bundles (`NRI_Table_Counties.zip`, `NRI_Table_CensusTracts.zip`) with packaged data dictionary and hazard metadata; no API key required |
| `get_fhfa.R` | XLSX/CSV download | FHFA House Price Index annual U.S., state, CBSA, county, ZIP5, and tract files; no API key required |
| `get_hud_chas.R` | CSV download | HUD source file |
| `get_hud_fmr.R` | CSV download | HUD source file |
| `get_irs_migration.R` | CSV download | IRS SOI source file |
| `get_irs_county_totals.R` | CSV download | Published IRS SOI domestic county totals in both directions for destination filing years 2012–2024. Optional `IRS_COUNTY_TOTALS_RAW_DIR` caches the source files. |
| `get_lehd_lodes.R` | CSV.gz download via `lehdr` or direct bulk files | LEHD LODES state-based `wac`, `rac`, and `od` files under the live `LODES8` root; current Census docs describe format `8.4` with data through `2023`; first-pass scope should stage WAC and RAC and defer OD |
| `get_lehd_qwi.R` | CSV.gz download / release metadata | LEHD QWI state-based public release files plus `version_qwi.txt`; no API key required; first-pass scope should prefer direct file ingestion unless a QWI-capable `lehdr` wrapper is explicitly pinned |
| `get_opportunity_insights_social_capital.R` | CSV download | Opportunity Insights Social Capital Atlas county and ZIP CSV releases hosted via Humdata; no API key required |
| `get_pep_components.R` | CSV download | Census PEP county all-data files for V2020 and V2025. Optional `PEP_RAW_DIR` caches the original files by their Census names. |
| `get_pep_intercensal_population.R` | XLSX download | Census NST-EST2020INT-POP workbook, November 2024. Uses `readxl` and the optional `PEP_RAW_DIR` cache. |
| `get_tea.R` | CSV download | Texas Education Agency |
| `../geo/get_tiger_geos.R` | API (`tigris`) | On-demand Census cartographic display geometry; requires an explicit state scope and no key |
| `../geo/build_places_analysis.R` | API (`tigris`) | National 2024 Census TIGER/Line Place analytical geometry; set `GEOGRAPHY_PLACE_ANALYSIS_STATE_SCOPE=ALL` for the sequential national build, or a bounded state scope for refresh/validation |
| `get_usda_food_atlas.R` | XLSX / ZIP download | USDA ERS Food Access Research Atlas current public release is 2019; ArcGIS REST service available for schema / QA |
| `get_usda_ers_typology.R` | CSV / XLSX download | USDA ERS `2023` Rural-Urban Continuum Codes and `2025` County Typology Codes; public downloads plus methodology pages; no API key required; note the Connecticut geography mismatch between planning regions and legacy counties when modeling Silver |
| `get_zillow.R` | CSV download | Zillow Research Data |
| `tx_school_acs_ingest.R` | API (`tidycensus`) | Census API key required |

Detailed source documentation lives under `foundations/data_dictionary/sources/`.
