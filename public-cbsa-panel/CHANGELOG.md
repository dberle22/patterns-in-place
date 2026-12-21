# Changelog

This project follows versioned, immutable data releases. Published versions are never silently
replaced; corrections ship as a new version with a coverage and schema comparison.

## v2026.2 — unreleased (candidate)

### Added

- The nine ACS industry sector shares that v2026.1 left out: `pct_acs_ind_ag_mining`,
  `pct_acs_ind_construction`, `pct_acs_ind_wholesale`, `pct_acs_ind_retail`,
  `pct_acs_ind_transport_util`, `pct_acs_ind_information`, `pct_acs_ind_finance_real`,
  `pct_acs_ind_other_services` and `pct_acs_ind_public_admin`. With the four already published,
  `economics_industry_wide` now carries the complete ACS C24030 sector family. The 13 shares sum
  to 1 and their squares sum to `acs_industry_concentration_hhi`, which is unchanged.

### Fixed

- Española, NM (CBSA `21580`) 2018: the ACS industry and income fields that v2026.1 published as
  NaN, and `acs_ind_total_emp` published as 0, are now NULL. Census suppressed these 2014–2018
  estimates for Rio Arriba County ([ACS errata note 125](https://www.census.gov/programs-surveys/acs/technical-documentation/errata/125.html)). It is the one documented
  exception to the required fields, listed in the table docs, Methodology and coverage report.
- The release build now fails on any NaN or infinite value in a numeric field.

### Changed

- `economics_industry_wide` lists its 13 ACS shares in C24030 sector order, between
  `acs_ind_total_emp` and `acs_industry_concentration_hhi`. Column names and values carried
  over from v2026.1 are unchanged; code that selects columns by position must be updated.

## v2026.1 — 2026-09-28

### Added

- Static OMB 2023 county-to-CBSA crosswalk for 935 current CBSAs.
- 2012–2024 ACS employment-composition and affordability panel fields.
- 2012–2024 county-derived BEA real GDP total and three optional GDP-industry shares.
- FY2012–FY2024 county-derived HUD two-bedroom FMR and FMR gap.
- Field-level source, formula, vintage, null-behavior, and coverage documentation.

### Intentionally excluded

- Zillow and Zillow-derived values; BEA RPP and metro real-personal-income fields; BEA GDP
  industry HHI; BFS, CBP, QCEW, CHAS, permits, vacancy, and occupancy measures.
