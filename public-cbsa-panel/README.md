# Metro & Micro Panel Release Workspace

This private workspace prepares **Patterns in Place: Metro & Micro Panel**, a small, citable public release from the Patterns in Place Gold layer. It is intentionally separate from the eventual `pip-metro-micro-panel` public repository: v2026.1 exports from the private Gold DuckDB, while the released data, documentation, and public-safe build code will later be copied into that standalone repository.

## Release contract

v2026.2 is the current version, published on Zenodo on 2026-12-21 ([DOI 10.5281/zenodo.25484415](https://doi.org/10.5281/zenodo.25484415)). It adds the nine remaining ACS industry shares to v2026.1 and documented nulls for Española, NM 2018 (see [CHANGELOG.md](CHANGELOG.md) and [RELEASES.md](RELEASES.md)). Each release contains a static current-vintage `cbsa_county_crosswalk` and two CBSA-year panels: `economics_industry_wide` and `affordability_wide`. It includes all 935 current metropolitan and micropolitan CBSAs. The v2026.1 scope is in [v2026.1_scope.md](spec/v2026.1_scope.md); the current allowlist is [config/tables.yml](config/tables.yml).

## Local release build

The release builder is intentionally private-monorepo tooling. It takes an explicit Foundations
DuckDB path and writes a new, gitignored output directory; it never records the local input path
in the public manifest.

Set up the pinned environment once with `uv sync --project public-cbsa-panel` (see
[BUILD.md](BUILD.md#setup)).

```sh
uv run --project public-cbsa-panel python public-cbsa-panel/scripts/build_release.py \
  --db foundations/etl/data/duckdb/patterns_in_place.duckdb \
  --output public-cbsa-panel/output/v2026.2-candidate \
  --version v2026.2 \
  --prior-manifest <v2026.1-download>/manifest.json \
  --allow-coverage-change
```

`--version` must match `config/tables.yml`. `--allow-coverage-change` acknowledges v2026.2's
reviewed schema change (nine added columns) against the v2026.1 manifest.

The command assumes it is run from the monorepo root. You can instead set
`PIP_FOUNDATIONS_DUCKDB` and pass `--db "$PIP_FOUNDATIONS_DUCKDB"`; Python does not load R's
`.Renviron` automatically.

The command validates the allowlist, keys, CBSA universe, null thresholds, and held-back source
boundary before writing ZSTD Parquet files, a bundled DuckDB with `_manifest`, `manifest.json`,
and `coverage_report.md`. To compare a refresh with a preceding release, pass
`--prior-manifest <path>`; row-count or schema changes require the explicit
`--allow-coverage-change` flag.

The detailed build flow and implementation choices are documented in [BUILD.md](BUILD.md).
Run the focused validation fixtures with:

```sh
uv run --project public-cbsa-panel python -m unittest \
  public-cbsa-panel/tests/test_release_validation.py public-cbsa-panel/tests/test_release_workflow.py
```

Every new version follows the release workflow in [BUILD.md](BUILD.md#release-workflow-and-approval):
build a candidate, compare it with the prior version (`scripts/compare_releases.py`), get Dan's
recorded approval, rebuild, and pass the pre-upload guard (`scripts/check_release.py`) before
anything goes to Zenodo.

The complete sequenced workplan, acceptance criteria, and Dan-owned publication tasks are in [BUILD_PLAN.md](BUILD_PLAN.md).

## Release sequence

- [x] Define v2026.1 table boundaries and exclusions.
- [x] Complete Epic 1: audit lineage and freeze `config/tables.yml`.
  - [x] Inventory candidate fields and inspect live Gold/crosswalk coverage.
  - [x] Confirm public `value_to_income` is ACS-based rather than Zillow-based.
  - [x] Resolve the primary-state derivation from the existing governed geography model.
  - [x] Record authoritative source-family references.
  - [x] Review sparse BEA/HUD coverage and approve the final field treatment.
  - [x] Freeze the approved allowlist in `config/tables.yml`.
- [x] Complete Epics 2–3: build the exporter, validation, and coverage report.
- [x] Complete Epic 4 documentation and configurable examples; run them against the canonical public URL during Epic 5.
- [x] Epic 5 data release: v2026.1 published on Zenodo, 2026-09-28.
- [x] v2 data release: v2026.2 published on Zenodo, 2026-12-21, through the release workflow in [BUILD.md](BUILD.md#release-workflow-and-approval).
- Remaining work for Epics 5 to 7 is tracked in Backlog.md under the milestones **Panel: v2026.1 launch** and **Panel: v2** (pip-14 to pip-23). See [BUILD_PLAN.md](BUILD_PLAN.md).

## Handoff rule

No build code, documentation, or output becomes public until the lineage audit has confirmed that every released field is in scope and has no Zillow dependency.
