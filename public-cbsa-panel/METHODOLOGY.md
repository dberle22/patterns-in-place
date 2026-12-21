# Methodology

## Purpose and release boundary

Patterns in Place: Metro & Micro Panel is a county-first panel for all current US metropolitan and micropolitan statistical areas (CBSAs). Version `v2026.2` contains a static county-to-CBSA crosswalk and annual CBSA measures for 2012–2024. It publishes only the fields documented in the table references; it does not publish Zillow, Regional Price Parities, BFS, CBP, QCEW, CHAS, permit, vacancy, or occupancy measures.

## Geography and crosswalk

The crosswalk uses the OMB 2023 delineation vintage and has 1,915 county-to-CBSA memberships covering 1,915 counties and 935 CBSAs: 393 metropolitan and 542 micropolitan areas. It is a current-vintage lookup, not a historical delineation series. A county can be reconciled to its current CBSA with `county_geoid` and `cbsa_code`.

`county_role` is the OMB central/outlying designation. `primary_state_abbr` and `primary_state_fips` are convenience fields: they select the first state suffix in the official CBSA title after matching that suffix to a member state. They do not replace the full member state information visible in the county rows.

## County-first aggregation

The release derives its CBSA measures from county-source inputs and the static crosswalk. Real GDP is summed across member counties. HUD two-bedroom FMR is a population-weighted mean across member counties. A value can be null when a required county input is suppressed or unavailable; null is not converted to zero or imputed.

## Time and source interpretation

- `year` for ACS fields is the end year of an ACS five-year estimate. Adjacent ACS windows overlap, so year-over-year changes are not independent annual measurements.
- BEA CAGDP9 values are annual real-GDP measures in chained dollars. Sector-to-total ratios are useful descriptive ratios, but chained-dollar components are not additive and should not be treated as nominal revenue shares.
- HUD FMR source periods are fiscal years. They share a numeric `year` with the ACS panel for convenient joining, but an FMR-year comparison should acknowledge that source-calendar difference.
- The crosswalk vintage is 2023. It does not change row by row or year by year.

## Derived measures

All shares below are stored as proportions, not percentages. Multiply by 100 for percentage display.

\[
annualized\_median\_rent = 12 \times median\_gross\_rent
\]

\[
rent\_to\_income = \frac{12 \times median\_gross\_rent}{median\_hh\_income}
\]

\[
value\_to\_income = \frac{median\_home\_value}{median\_hh\_income}
\]

\[
fmr\_gap\_2br\_vs\_median\_rent = hud\_fmr\_2br - median\_gross\_rent
\]

Each published ACS or BEA industry share is its documented industry numerator divided by its corresponding total.

The ACS industry shares are the complete family of 13 sectors in ACS table C24030: agriculture/mining, construction, manufacturing, wholesale, retail, transportation/utilities, information, finance/real estate, professional, education/health, arts/accommodation/food, other services, and public administration. Each share adds the male and female lines for its sector and divides by `C24030_001`, the civilian employed population age 16 and over. Since `v2026.2` all 13 are published (`v2026.1` published four), so the concentration index can be decomposed:

\[
\sum_{s=1}^{13} pct\_acs\_ind_s = 1, \qquad acs\_industry\_concentration\_hhi = \sum_{s=1}^{13} pct\_acs\_ind_s^{\,2}
\]

The release build checks both identities for every CBSA-year, to within 10⁻⁹, and fails if either does not hold. The HHI ranges from 1/13 ≈ 0.077 (employment spread evenly) to 1 (all in one sector).

## Coverage and missingness

The fact tables have 928 CBSAs in 2012–2021 and 935 in 2022–2024. Required ACS fields are complete within those table rows, with one documented exception: Española, NM (CBSA `21580`) in 2018, described under known limitations. Optional county-derived values have narrower coverage:

| Field family | Observed annual coverage, 2012–2024 |
| --- | --- |
| BEA real GDP total | 913 CBSAs each year |
| BEA manufacturing GDP share | 788–840 CBSAs |
| BEA professional GDP share | 334–471 CBSAs |
| BEA education/health GDP share | 671–801 CBSAs |
| HUD two-bedroom FMR and FMR gap | 928 CBSAs each year |

The release-specific `coverage_report.md` is authoritative: it is generated from the artifacts and shows annual non-null counts for every numeric field. Users should filter or report the available geography count for any optional field rather than assuming a balanced panel.

## Source attribution

The public source family references and upstream variables are in [audit/source_references.md](audit/source_references.md) and the per-table references in [`docs/`](docs/). Federal source data remain subject to their agencies' terms and attribution guidance; see [FEDERAL_SOURCE_ATTRIBUTION.md](FEDERAL_SOURCE_ATTRIBUTION.md).

## Known limitations

Española, NM (CBSA `21580`, Rio Arriba County) has NULL ACS income and industry fields for 2018: `acs_ind_total_emp`, the 13 `pct_acs_ind_*` shares, `acs_industry_concentration_hhi`, `median_hh_income`, `rent_to_income` and `value_to_income`. Census suppressed the county's 2014–2018 ACS 5-year income, earnings, labor force and employment estimates after a data collection error ([ACS errata note 125](https://www.census.gov/programs-surveys/acs/technical-documentation/errata/125.html)). The same note advises against comparing the county's 2013–2017 estimates for those topics with other ACS estimates. This is the only exception to the required fields' completeness, it is recorded in the release contract and coverage report, and the build fails on any NaN or infinite value. v2026.1 published these cells as NaN (and `acs_ind_total_emp` as 0).

BEA professional and education/health GDP shares have unexpectedly low coverage for major sectors. They remain optional, source-faithful fields—not headline measures—until a dedicated review determines whether the gaps arise from upstream suppression, industry-line mapping, or county-to-CBSA aggregation behavior. The investigation plan is in [FUTURE_RELEASE_NOTES.md](FUTURE_RELEASE_NOTES.md).
