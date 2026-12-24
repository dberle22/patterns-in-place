# Patterns in Place: Metro & Micro Panel

Patterns in Place: Metro & Micro Panel is a county-first public panel for all current US
metropolitan and micropolitan statistical areas: a static county-to-CBSA crosswalk plus annual
economics and affordability measures for 2012–2024.

## Release status

This repository is the public documentation and code home for the panel. The current version,
`v2026.2`, is an immutable Zenodo dataset record with ZSTD Parquet files, a bundled DuckDB
database, `manifest.json`, and `coverage_report.md`. It carries all 13 ACS industry sector
shares; see the [changelog](CHANGELOG.md) for what changed from `v2026.1`.

[Download v2026.2 from Zenodo](https://zenodo.org/records/25484415) ·
[Version DOI](https://doi.org/10.5281/zenodo.25484415) ·
[Concept DOI (all versions)](https://doi.org/10.5281/zenodo.23020705)

[v2026.1](https://zenodo.org/records/23020706) remains available unchanged.

## Tables

| Table | Grain | Coverage |
| --- | --- | --- |
| `cbsa_county_crosswalk` | County-to-current-CBSA membership | OMB 2023; 1,915 memberships; 935 CBSAs |
| `economics_industry_wide` | CBSA-year | 2012–2024; ACS employment mix and optional county-derived BEA GDP measures |
| `affordability_wide` | CBSA-year | 2012–2024; ACS housing/income and optional county-derived HUD FMR measures |

## Using a published release

Download the versioned Zenodo release assets to one directory, then verify them before analysis:

```sh
python3 scripts/verify_release.py --release-dir path/to/v2026.2
```

Open the bundled DuckDB file with DuckDB, or query the Parquet files directly. The examples in
[`examples/`](examples/) run the same query on a downloaded release directory:

| Example | Needs | Run |
| --- | --- | --- |
| [`quickstart.sql`](examples/quickstart.sql) | DuckDB CLI | `cd path/to/v2026.2 && duckdb -c ".read path/to/quickstart.sql"` |
| [`quickstart.py`](examples/quickstart.py) | `pip install duckdb pandas` | `python quickstart.py path/to/v2026.2` |
| [`quickstart.R`](examples/quickstart.R) | `install.packages(c("DBI", "duckdb"))` | `Rscript quickstart.R path/to/v2026.2` |

## Important caveats

- The crosswalk is static at the 2023 delineation vintage; it does not represent historical
  county membership.
- ACS values are five-year estimates. Adjacent years overlap and should not be read as
  independent annual samples.
- BEA GDP sector shares have uneven coverage. In particular, professional GDP share is available
  for 334–471 CBSAs per year, and education/health GDP share for 671–801. Check field coverage
  before analysis.
- Española, NM (CBSA `21580`) has NULL ACS income and industry fields for 2018, because Census
  suppressed those estimates for Rio Arriba County ([ACS errata note 125](https://www.census.gov/programs-surveys/acs/technical-documentation/errata/125.html)). v2026.1
  published the same cells as NaN, with `acs_ind_total_emp` as 0; treat them as missing there.
- HUD FMR source periods are fiscal years. All optional-field null counts appear in the versioned
  `coverage_report.md`.

## Documentation and citation

Read [Methodology](METHODOLOGY.md), the [table references](docs/),
[release history](RELEASES.md), [release-build approach](RELEASE_BUILD.md), and
[future-release notes](FUTURE_RELEASE_NOTES.md).

Release artifacts and documentation are licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); code is MIT licensed. Cite:

> Berle, Dan. *Patterns in Place: Metro & Micro Panel*, v2026.2. Patterns in Place.
> https://doi.org/10.5281/zenodo.25484415

For the dataset as a whole across versions, cite the concept DOI
https://doi.org/10.5281/zenodo.23020705.
