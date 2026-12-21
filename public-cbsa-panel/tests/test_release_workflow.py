"""Fixtures for the release comparison and the pre-upload guard; no Foundations DuckDB needed."""

import csv
import importlib.util
import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

import pyarrow as pa
import yaml


PROJECT_DIR = Path(__file__).resolve().parents[1]


def load(name):
    spec = importlib.util.spec_from_file_location(name, PROJECT_DIR / "scripts" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


BUILD = load("build_release")
COMPARE = load("compare_releases")
CHECK = load("check_release")

TODAY = datetime(2026, 12, 20, tzinfo=timezone.utc)
CITATION = """cff-version: 1.2.0
title: "Test panel"
version: {version}
doi: 10.5281/zenodo.{record}
url: https://zenodo.org/records/{record}
"""


def column(name, kind):
    return {"name": name, "source": name, "type": kind}


def contract(version, status, with_new_share, with_exception):
    fact_columns = [column("geo_level", "VARCHAR"), column("geo_id", "VARCHAR"), column("year", "INTEGER"),
                    column("total", "DOUBLE"), column("pct_a", "DOUBLE")]
    if with_new_share:
        fact_columns.insert(4, column("pct_b", "DOUBLE"))
    fact = {"source_table": "gold.fact", "primary_key": ["geo_level", "geo_id", "year"], "columns": fact_columns}
    if with_exception:
        fact["null_exceptions"] = [{"key": {"geo_id": "21580", "year": 2018}, "columns": ["total"], "reason": "test"}]
    return {
        "release": {"title": "Test panel", "version": version, "status": status, "geographic_universe": "2 CBSAs"},
        "tables": {
            "cbsa_county_crosswalk": {
                "source_table": "silver.xwalk", "primary_key": ["county_geoid", "cbsa_code"],
                "columns": [column("county_geoid", "VARCHAR"), column("cbsa_code", "VARCHAR")],
            },
            "economics_industry_wide": fact,
        },
    }


def tables(with_new_share, total_at_exception):
    fact = {
        "geo_level": ["cbsa"] * 3, "geo_id": ["21580", "21580", "10000"], "year": [2018, 2019, 2018],
        "total": pa.array([total_at_exception, 5.0, 7.0], pa.float64()), "pct_a": [0.25, 0.5, 0.75],
    }
    if with_new_share:
        fact = {**{k: fact[k] for k in ("geo_level", "geo_id", "year", "total")},
                "pct_b": [0.1, 0.2, 0.3], "pct_a": fact["pct_a"]}
    return {
        "cbsa_county_crosswalk": pa.table({"county_geoid": ["01001", "02001"], "cbsa_code": ["10000", "21580"]}),
        "economics_industry_wide": pa.table(fact),
    }


class ReleaseWorkflowTest(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        self.lineage = self.root / "lineage.csv"
        with self.lineage.open("w", newline="") as handle:
            csv.writer(handle).writerow(["public_table", "public_column", "private_source"])

        # The prior release published NaN at the exception cell, as v2026.1 did.
        self.prior = self.root / "prior" / "v2026.1"
        BUILD.write_artifacts(tables(False, float("nan")), contract("v2026.1", "approved_for_publication", False, False),
                              self.lineage, self.prior)
        (self.prior / "CITATION.cff").write_text(CITATION.format(version="v2026.1", record="111"))

        self.project = self.root / "project"
        (self.project / "config").mkdir(parents=True)
        self.write_project("v2026.2", "approved_for_publication", "## v2026.2 — 2026-12-20\n")

    def tearDown(self):
        self.temp_dir.cleanup()

    def write_project(self, version, status, changelog_heading, record="222"):
        candidate_contract = contract(version, status, True, True)
        (self.project / "config" / "tables.yml").write_text(yaml.safe_dump(candidate_contract))
        (self.project / "CHANGELOG.md").write_text(f"# Changelog\n\n{changelog_heading}\n## v2026.1 — 2026-09-28\n")
        (self.project / "CITATION.cff").write_text(CITATION.format(version=version, record=record))
        return candidate_contract

    def build(self, name, status="approved_for_publication", version="v2026.2", record="222", **changes):
        """Write a candidate release directory, with its CITATION.cff, as the upload set."""

        release_dir = self.root / "out" / name
        data = tables(True, None)
        if changes.get("changed_pct_a"):
            data["economics_industry_wide"] = data["economics_industry_wide"].set_column(
                5, "pct_a", pa.array([0.25, 0.5, 0.8]))
        BUILD.write_artifacts(data, contract(version, status, True, True), self.lineage, release_dir)
        (release_dir / "CITATION.cff").write_text(CITATION.format(version=version, record=record))
        return release_dir

    def check(self, release_dir, version="v2026.2", tag="v2026.2", reviewed=None, today=TODAY):
        return CHECK.check_release(release_dir, version, tag, self.prior, self.project, reviewed, today)

    # Comparison

    def test_comparison_reports_added_column_and_exception_change_only(self):
        report, summary = COMPARE.compare_releases(self.prior, self.build("v2026.2"))
        self.assertIn("Added (1): `pct_b`", report)
        self.assertIn("keep their relative order, but 1 change position: `pct_a`", report)
        self.assertIn("New documented null exception (geo_id = 21580, year = 2018): `total`", report)
        self.assertIn("| `total` | 3 | 2 | -1 |", report)
        self.assertIn("| 2018 | 2 → 1 |", report)
        # NaN → NULL inside the exception row is the only value change.
        self.assertIn("| `total` | 1 | 0 |", report)
        self.assertEqual(summary["value_changes_outside_exceptions"], 0)
        self.assertIn("1 of 2 carried-over non-key columns are identical", report)

    def test_comparison_counts_value_changes_outside_exceptions(self):
        report, summary = COMPARE.compare_releases(self.prior, self.build("v2026.2", changed_pct_a=True))
        self.assertEqual(summary["value_changes_outside_exceptions"], 1)
        self.assertIn("10000/2018: 0.75 → 0.8", report)

    # Pre-upload guard

    def test_approved_release_passes(self):
        reviewed = self.build("v2026.2-candidate", status="candidate_pending_review")
        self.assertEqual(self.check(self.build("v2026.2"), reviewed=reviewed), [])

    def test_unapproved_candidate_fails(self):
        self.write_project("v2026.2", "candidate_pending_review", "## v2026.2 — 2026-12-20\n")
        errors = self.check(self.build("v2026.2", status="candidate_pending_review"))
        self.assertTrue(any("manifest.json status" in error for error in errors))
        self.assertTrue(any("config/tables.yml status" in error for error in errors))

    def test_tag_directory_and_citation_must_agree(self):
        release_dir = self.build("v2026.2-final")
        (release_dir / "CITATION.cff").write_text(CITATION.format(version="v2026.1", record="111"))
        errors = self.check(release_dir, tag="v2026.3")
        joined = "\n".join(errors)
        for where in ("tag says 'v2026.3'", "directory name says 'v2026.2-final'", "CITATION.cff says 'v2026.1'"):
            self.assertIn(where, joined)
        self.assertIn("prior version's record 111", joined)
        self.assertIn("differs from the committed", joined)

    def test_version_naming_rule(self):
        release_dir = self.build("v2026.2")
        january = datetime(2027, 1, 5, tzinfo=timezone.utc)
        self.assertTrue(any("today is 2027-01-05" in error for error in self.check(release_dir, today=january)))
        self.assertEqual(CHECK.naming_errors("v2027.1", "v2026.1", january), [])
        self.assertTrue(CHECK.naming_errors("v2026.3", "v2026.1", TODAY))
        self.assertTrue(CHECK.naming_errors("v2026.1", "v2026.1", TODAY))
        self.assertTrue(CHECK.naming_errors("2026.2", "v2026.1", TODAY))

    def test_undated_changelog_fails(self):
        self.write_project("v2026.2", "approved_for_publication", "## v2026.2 — unreleased (candidate)\n")
        self.assertTrue(any("dated heading" in error for error in self.check(self.build("v2026.2"))))

    def test_file_set_and_hashes(self):
        release_dir = self.build("v2026.2")
        (release_dir / ".DS_Store").write_text("")
        (release_dir / "coverage_report.md").unlink()
        with (release_dir / "cbsa_county_crosswalk.parquet").open("ab") as handle:
            handle.write(b"x")
        joined = "\n".join(self.check(release_dir))
        self.assertIn("Missing from the upload set: coverage_report.md", joined)
        self.assertIn("Not part of the upload set (remove before uploading): .DS_Store", joined)
        self.assertIn("cbsa_county_crosswalk.parquet does not match its manifest hash", joined)

    def test_build_that_differs_from_reviewed_candidate_fails(self):
        reviewed = self.build("v2026.2-candidate", status="candidate_pending_review")
        errors = self.check(self.build("v2026.2", changed_pct_a=True), reviewed=reviewed)
        self.assertTrue(any("differs from the reviewed candidate" in error for error in errors))

    def test_prior_release_cannot_be_the_upload(self):
        errors = self.check(self.prior, version="v2026.1", tag="v2026.1")
        self.assertTrue(any("is the prior release" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
