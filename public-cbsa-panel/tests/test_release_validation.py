"""Focused release-build fixtures that do not open the in-progress Foundations DuckDB."""

import csv
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

import duckdb
import pyarrow as pa
import yaml


PROJECT_DIR = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("build_release", PROJECT_DIR / "scripts" / "build_release.py")
BUILD_RELEASE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(BUILD_RELEASE)


class ReleaseValidationTest(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        self.config_path = self.root / "config.yml"
        self.lineage_path = self.root / "lineage.csv"
        self.config_path.write_text("tables: {}\n")
        rows = [
            ("cbsa_county_crosswalk", "county_geoid", "county_geoid"),
            ("cbsa_county_crosswalk", "cbsa_code", "cbsa_code"),
            ("economics_industry_wide", "geo_level", "geo_level"),
            ("economics_industry_wide", "geo_id", "geo_id"),
            ("economics_industry_wide", "year", "year"),
            ("affordability_wide", "geo_level", "geo_level"),
            ("affordability_wide", "geo_id", "geo_id"),
            ("affordability_wide", "year", "year"),
        ]
        with self.lineage_path.open("w", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["public_table", "public_column", "private_source"])
            writer.writerows(rows)

        self.contract = {
            "release": {"title": "Test panel", "version": "v-test", "status": "test", "geographic_universe": "2 current CBSAs"},
            "tables": {
                "cbsa_county_crosswalk": {
                    "source_table": "silver.xwalk_cbsa_county", "primary_key": ["county_geoid", "cbsa_code"],
                    "columns": [
                        {"name": "county_geoid", "source": "county_geoid", "type": "VARCHAR", "max_null_rate": 0},
                        {"name": "cbsa_code", "source": "cbsa_code", "type": "VARCHAR", "max_null_rate": 0},
                    ],
                },
                "economics_industry_wide": self.fact_contract("gold.economics_industry_wide"),
                "affordability_wide": self.fact_contract("gold.affordability_wide"),
            },
        }
        self.tables = {
            "cbsa_county_crosswalk": pa.table({"county_geoid": ["01001", "02001"], "cbsa_code": ["10000", "20000"]}),
            "economics_industry_wide": pa.table({"geo_level": ["cbsa"], "geo_id": ["10000"], "year": [2024]}),
            "affordability_wide": pa.table({"geo_level": ["cbsa"], "geo_id": ["10000"], "year": [2024]}),
        }

    @staticmethod
    def fact_contract(source_table):
        return {
            "source_table": source_table,
            "primary_key": ["geo_level", "geo_id", "year"],
            "columns": [
                {"name": "geo_level", "source": "geo_level", "type": "VARCHAR", "max_null_rate": 0},
                {"name": "geo_id", "source": "geo_id", "type": "VARCHAR", "max_null_rate": 0},
                {"name": "year", "source": "year", "type": "INTEGER", "max_null_rate": 0},
            ],
        }

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_valid_tables_pass(self):
        BUILD_RELEASE.validate_release_tables(self.tables, self.contract, self.config_path, self.lineage_path)

    def test_duplicate_fact_key_fails(self):
        tables = dict(self.tables)
        tables["economics_industry_wide"] = pa.concat_tables([
            self.tables["economics_industry_wide"], self.tables["economics_industry_wide"]
        ])
        with self.assertRaisesRegex(ValueError, "duplicate primary keys"):
            BUILD_RELEASE.validate_release_tables(tables, self.contract, self.config_path, self.lineage_path)

    def test_non_cbsa_fact_fails(self):
        tables = dict(self.tables)
        tables["affordability_wide"] = pa.table({"geo_level": ["county"], "geo_id": ["10000"], "year": [2024]})
        with self.assertRaisesRegex(ValueError, "non-CBSA geography"):
            BUILD_RELEASE.validate_release_tables(tables, self.contract, self.config_path, self.lineage_path)

    @staticmethod
    def share_table(shares_by_row, hhi_by_row):
        columns = {"geo_level": ["cbsa"] * len(hhi_by_row), "geo_id": [f"{i:05d}" for i in range(len(hhi_by_row))]}
        for index in range(3):
            columns[f"pct_x_{index}"] = [row[index] if row is not None else None for row in shares_by_row]
        columns["hhi"] = hhi_by_row
        return pa.table(columns)

    FAMILY = {"prefix": "pct_x_", "members": 3, "hhi": "hhi", "tolerance": 1e-9}

    def test_share_family_passes_complete_and_all_null_rows(self):
        table = self.share_table([(0.5, 0.3, 0.2), None], [0.38, None])
        self.assertEqual(BUILD_RELEASE.share_family_errors(table, "t", self.FAMILY), [])

    def test_share_family_sum_and_hhi_mismatch_fail(self):
        table = self.share_table([(0.5, 0.3, 0.1)], [0.38])
        errors = BUILD_RELEASE.share_family_errors(table, "t", self.FAMILY)
        self.assertTrue(any("do not sum to 1" in error for error in errors))
        self.assertTrue(any("squared shares" in error for error in errors))

    def test_share_family_partial_null_and_nan_fail(self):
        partial = self.share_table([(0.5, 0.5, None)], [0.5])
        self.assertRegex(BUILD_RELEASE.share_family_errors(partial, "t", self.FAMILY)[0], "only some")
        nan_row = self.share_table([(float("nan"),) * 3], [float("nan")])
        self.assertEqual(len(BUILD_RELEASE.share_family_errors(nan_row, "t", self.FAMILY)), 2)

    def test_share_family_member_count_fails(self):
        table = self.share_table([(0.5, 0.3, 0.2)], [0.38])
        family = dict(self.FAMILY, members=13)
        self.assertRegex(BUILD_RELEASE.share_family_errors(table, "t", family)[0], "declares 13")

    EXCEPTION_CONTRACT = {
        "null_exceptions": [{
            "key": {"geo_id": "21580", "year": 2018}, "columns": ["total", "income"],
            "zero_is_missing": ["total"], "reason": "test",
        }]
    }

    @staticmethod
    def exception_table(total, income):
        return pa.table({
            "geo_id": ["21580", "21580", "10000"], "year": [2018, 2019, 2018],
            "total": [total, 5.0, 7.0], "income": [income, 40000.0, 50000.0],
        })

    def test_null_exception_replaces_only_its_cells(self):
        table = BUILD_RELEASE.apply_null_exceptions(
            self.exception_table(0.0, float("nan")), "t", self.EXCEPTION_CONTRACT
        )
        self.assertEqual(table.column("total").to_pylist(), [None, 5.0, 7.0])
        self.assertEqual(table.column("income").to_pylist(), [None, 40000.0, 50000.0])
        self.assertEqual(BUILD_RELEASE.non_finite_errors(table, "t"), [])

    def test_null_exception_with_real_value_fails(self):
        with self.assertRaisesRegex(ValueError, "real value 33000.0"):
            BUILD_RELEASE.apply_null_exceptions(self.exception_table(0.0, 33000.0), "t", self.EXCEPTION_CONTRACT)

    def test_null_exception_zero_is_real_unless_declared(self):
        contract = json.loads(json.dumps(self.EXCEPTION_CONTRACT))
        contract["null_exceptions"][0]["zero_is_missing"] = []
        with self.assertRaisesRegex(ValueError, "total, which now has the real value 0.0"):
            BUILD_RELEASE.apply_null_exceptions(self.exception_table(0.0, float("nan")), "t", contract)

    def test_null_outside_exception_row_still_counts(self):
        tables = dict(self.tables)
        tables["affordability_wide"] = pa.table({
            "geo_level": ["cbsa", "cbsa"], "geo_id": ["21580", "10000"], "year": [2018, 2018],
            "income": pa.array([33000.0, None], pa.float64()),
        })
        contract = json.loads(json.dumps(self.contract))
        contract["tables"]["affordability_wide"]["columns"].append(
            {"name": "income", "source": "income", "type": "DOUBLE", "max_null_rate": 0}
        )
        contract["tables"]["affordability_wide"]["null_exceptions"] = [
            {"key": {"geo_id": "21580", "year": 2018}, "columns": ["income"], "reason": "test"}
        ]
        with self.lineage_path.open("a", newline="") as handle:
            csv.writer(handle).writerow(["affordability_wide", "income", "income"])
        with self.assertRaisesRegex(ValueError, "income null rate"):
            BUILD_RELEASE.validate_release_tables(tables, contract, self.config_path, self.lineage_path)

    def test_null_exception_without_matching_row_fails(self):
        contract = {"null_exceptions": [dict(self.EXCEPTION_CONTRACT["null_exceptions"][0], key={"geo_id": "99999", "year": 2018})]}
        with self.assertRaisesRegex(ValueError, "matches 0 rows"):
            BUILD_RELEASE.apply_null_exceptions(self.exception_table(0.0, float("nan")), "t", contract)

    def test_nan_and_infinity_fail_validation(self):
        tables = dict(self.tables)
        tables["affordability_wide"] = pa.table({
            "geo_level": ["cbsa", "cbsa"], "geo_id": ["10000", "20000"], "year": [2024, 2024],
            "income": [float("nan"), float("inf")],
        })
        contract = json.loads(json.dumps(self.contract))
        contract["tables"]["affordability_wide"]["columns"].append({"name": "income", "source": "income", "type": "DOUBLE"})
        with self.lineage_path.open("a", newline="") as handle:
            csv.writer(handle).writerow(["affordability_wide", "income", "income"])
        with self.assertRaisesRegex(ValueError, "income has 2 NaN or infinite values"):
            BUILD_RELEASE.validate_release_tables(tables, contract, self.config_path, self.lineage_path)

    def test_exception_cells_do_not_count_against_null_rate(self):
        tables = dict(self.tables)
        tables["affordability_wide"] = pa.table({
            "geo_level": ["cbsa"], "geo_id": ["21580"], "year": [2018], "income": pa.array([None], pa.float64()),
        })
        contract = json.loads(json.dumps(self.contract))
        contract["tables"]["affordability_wide"]["columns"].append(
            {"name": "income", "source": "income", "type": "DOUBLE", "max_null_rate": 0}
        )
        with self.lineage_path.open("a", newline="") as handle:
            csv.writer(handle).writerow(["affordability_wide", "income", "income"])
        with self.assertRaisesRegex(ValueError, "null rate"):
            BUILD_RELEASE.validate_release_tables(tables, contract, self.config_path, self.lineage_path)
        contract["tables"]["affordability_wide"]["null_exceptions"] = [
            {"key": {"geo_id": "21580", "year": 2018}, "columns": ["income"], "reason": "test"}
        ]
        BUILD_RELEASE.validate_release_tables(tables, contract, self.config_path, self.lineage_path)

    def test_artifacts_and_prior_manifest_guard(self):
        artifact_dir = self.root / "artifacts"
        manifest = BUILD_RELEASE.write_artifacts(self.tables, self.contract, self.lineage_path, artifact_dir)
        self.assertTrue((artifact_dir / "manifest.json").is_file())
        self.assertTrue((artifact_dir / "coverage_report.md").is_file())
        with duckdb.connect(str(artifact_dir / "pip-metro-micro-panel.duckdb"), read_only=True) as connection:
            table_names = {row[0] for row in connection.execute("SHOW TABLES").fetchall()}
        self.assertTrue({"cbsa_county_crosswalk", "economics_industry_wide", "affordability_wide", "_manifest"}.issubset(table_names))

        manifest["tables"]["economics_industry_wide"]["row_count"] = 999
        prior_path = self.root / "prior-manifest.json"
        prior_path.write_text(json.dumps(manifest))
        blocked_dir = self.root / "blocked-artifacts"
        with self.assertRaisesRegex(ValueError, "allow-coverage-change"):
            BUILD_RELEASE.write_artifacts(self.tables, self.contract, self.lineage_path, blocked_dir, prior_path)
        self.assertFalse(blocked_dir.exists())


if __name__ == "__main__":
    unittest.main()
