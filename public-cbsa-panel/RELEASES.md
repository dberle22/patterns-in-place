# Releases

## v2026.2

**Status:** published December 21, 2026. This is the current version.

- **Zenodo record:** [zenodo.org/records/25484415](https://zenodo.org/records/25484415)
- **Version DOI:** [10.5281/zenodo.25484415](https://doi.org/10.5281/zenodo.25484415)
- **Concept DOI:** [10.5281/zenodo.23020705](https://doi.org/10.5281/zenodo.23020705), shared
  with v2026.1
- **GitHub release:** [v2026.2](https://github.com/dberle22/metro_micro_panel/releases/tag/v2026.2),
  a companion code and documentation release. It attaches no data files; Zenodo is canonical.

**Check after publication, December 21, 2026: passed.** All seven files downloaded from the
record are byte-identical to the approved build, and `scripts/verify_release.py` passes on the
download. Zenodo shows version v2026.2, CC BY 4.0, resource type Dataset, under the concept DOI
above. The v2026.1 record is unchanged.

v2026.2 adds the nine remaining ACS industry sector shares, so `economics_industry_wide` carries
all 13 shares in ACS table C24030. It also publishes Española, NM 2018 as documented NULLs instead
of NaN. Row counts are unchanged from v2026.1. Apart from the Española 2018 cells, every value in
a column that v2026.1 also published is identical. Columns that v2026.1 published now sit later in
`economics_industry_wide`, so select columns by name. Details are in [CHANGELOG.md](CHANGELOG.md).

The release has the same seven files as v2026.1: three ZSTD Parquet files, one bundled DuckDB
file, `manifest.json`, `coverage_report.md` and `CITATION.cff`.

## v2026.1

**Status:** published September 28, 2026.

- **Zenodo record:** [zenodo.org/records/23020706](https://zenodo.org/records/23020706)
- **Version DOI:** [10.5281/zenodo.23020706](https://doi.org/10.5281/zenodo.23020706)
- **Concept DOI:** [10.5281/zenodo.23020705](https://doi.org/10.5281/zenodo.23020705)
- **GitHub release:** [v2026.1](https://github.com/dberle22/metro_micro_panel/releases/tag/v2026.1),
  a companion code and documentation release. It attaches no data files; Zenodo is canonical.

**Metadata check, December 19, 2026: passed.** Both DOIs resolve to record 23020706. Zenodo
shows version v2026.1, CC BY 4.0, resource type Dataset, and seven files. GitHub's "Cite this
repository" reads `CITATION.cff`, and the `LICENSE`, `DATA_LICENSE.md` and
`FEDERAL_SOURCE_ATTRIBUTION.md` links resolve. The Zenodo GitHub integration is off for this
repository, so GitHub releases do not create Zenodo records.

**Known issue:** Española, NM (CBSA `21580`) in 2018 has NaN, not NULL, in
`median_hh_income`, `rent_to_income` and `value_to_income` (`affordability_wide`) and in the four
ACS industry shares and `acs_industry_concentration_hhi` (`economics_industry_wide`), where
`acs_ind_total_emp` is 0. The docs call these fields never null. Census suppressed these 2014–2018
estimates for Rio Arriba County ([ACS errata note 125](https://www.census.gov/programs-surveys/acs/technical-documentation/errata/125.html)). Treat the cells as missing; in
DuckDB, `isnan(x)` finds them. v2026.2 publishes them as documented NULLs. v2026.1 itself is not
changed.

This first version contains:

- OMB 2023 static county-to-CBSA crosswalk for all 935 current CBSAs.
- 2012–2024 ACS employment-composition and affordability measures.
- 2012–2024 county-derived BEA real GDP total and three optional industry shares.
- FY2012–FY2024 county-derived HUD two-bedroom FMR and FMR gap.

The immutable release contains three ZSTD Parquet files, one bundled DuckDB file,
`manifest.json`, `coverage_report.md`, and `CITATION.cff`. The manifest records artifact hashes
and release-specific provenance.
