#!/usr/bin/env python3
"""Pre-upload guard for a Metro & Micro Panel release.

Run this on the exact directory you are about to upload to Zenodo. It changes nothing; it fails,
listing every problem, unless:

- the version, the tag, the directory name, ``manifest.json``, the bundled ``_manifest`` table,
  ``config/tables.yml``, ``CITATION.cff`` and a dated ``CHANGELOG.md`` heading all agree;
- the version follows the naming rule ``vYYYY.N``: YYYY is the current UTC year, and N is one
  more than the prior version's in the same year, or 1 in a new year;
- the citation names a DOI other than the prior version's, so the new record cannot cite the old;
- the manifest and the contract both say ``approved_for_publication``;
- the directory holds exactly the expected files, and every hash matches the manifest;
- given the candidate Dan reviewed, the tables are byte-identical to it.

Zenodo versions are immutable, so a mistake caught after upload means another version. This
check exists to catch it before.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import duckdb
import yaml


APPROVED = "approved_for_publication"
VERSION_PATTERN = re.compile(r"^v(\d{4})\.([1-9]\d*)$")
EXTRA_UPLOAD_FILES = ("manifest.json", "coverage_report.md", "CITATION.cff")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def parse_version(version: str) -> tuple[int, int] | None:
    match = VERSION_PATTERN.match(version)
    return (int(match.group(1)), int(match.group(2))) if match else None


def read_citation(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {}
    data = yaml.safe_load(path.read_text())
    return data if isinstance(data, dict) else {}


def doi_record_id(doi: str | None) -> str | None:
    """The record number in a Zenodo DOI, which also appears in its record URL."""

    match = re.search(r"zenodo\.(\d+)$", doi or "")
    return match.group(1) if match else None


def naming_errors(version: str, prior_version: str | None, today: datetime) -> list[str]:
    parsed = parse_version(version)
    if parsed is None:
        return [f"Version {version!r} does not follow vYYYY.N."]
    year, number = parsed
    errors = []
    if year != today.year:
        errors.append(
            f"Version {version} names {year}, but today is {today.date()} UTC; a release published "
            f"in {today.year} is named v{today.year}.N. Rebuild under the right name."
        )
    prior = parse_version(prior_version or "")
    if prior_version is not None and prior is None:
        errors.append(f"Prior version {prior_version!r} does not follow vYYYY.N.")
    elif prior is not None:
        expected = (year, prior[1] + 1) if year == prior[0] else (year, 1)
        if (year, number) <= prior:
            errors.append(f"Version {version} is not newer than the prior version {prior_version}.")
        elif (year, number) != expected:
            errors.append(f"Version {version} skips a number; after {prior_version} it should be v{expected[0]}.{expected[1]}.")
    return errors


def changelog_errors(changelog_path: Path, version: str) -> list[str]:
    if not changelog_path.is_file():
        return [f"Missing changelog: {changelog_path}"]
    heading = re.compile(rf"^## {re.escape(version)} — (\d{{4}}-\d{{2}}-\d{{2}})\s*$", re.MULTILINE)
    if heading.search(changelog_path.read_text()):
        return []
    return [f"CHANGELOG.md has no dated heading `## {version} — YYYY-MM-DD`; replace any 'unreleased' heading with the publication date."]


def file_set_errors(release_dir: Path, manifest: dict[str, Any]) -> list[str]:
    expected = {table["parquet"]["file"] for table in manifest["tables"].values()}
    expected |= {manifest["bundled_duckdb"]["file"], *EXTRA_UPLOAD_FILES}
    present = {path.name for path in release_dir.iterdir()}
    errors = []
    if missing := sorted(expected - present):
        errors.append("Missing from the upload set: " + ", ".join(missing))
    if extra := sorted(present - expected):
        errors.append("Not part of the upload set (remove before uploading): " + ", ".join(extra))
    return errors


def hash_errors(release_dir: Path, manifest: dict[str, Any]) -> list[str]:
    errors = []
    artifacts = [(table["parquet"]["file"], table["parquet"]["sha256"]) for table in manifest["tables"].values()]
    artifacts.append((manifest["bundled_duckdb"]["file"], manifest["bundled_duckdb"]["sha256"]))
    for file_name, expected in artifacts:
        path = release_dir / file_name
        if path.is_file() and sha256(path) != expected:
            errors.append(f"{file_name} does not match its manifest hash.")
    return errors


def bundled_manifest_errors(release_dir: Path, manifest: dict[str, Any]) -> list[str]:
    path = release_dir / manifest["bundled_duckdb"]["file"]
    if not path.is_file():
        return []
    with duckdb.connect(str(path), read_only=True) as connection:
        rows = connection.execute("SELECT release_version, table_name, row_count FROM _manifest").fetchall()
    errors = []
    versions = {row[0] for row in rows}
    if versions != {manifest["version"]}:
        errors.append(f"Bundled _manifest names {sorted(versions)}, not {manifest['version']}.")
    counts = {row[1]: row[2] for row in rows}
    expected = {name: table["row_count"] for name, table in manifest["tables"].items()}
    if counts != expected:
        errors.append("Bundled _manifest row counts do not match manifest.json.")
    return errors


def reviewed_candidate_errors(release_dir: Path, manifest: dict[str, Any], reviewed_dir: Path) -> list[str]:
    """The approved build may differ from the reviewed candidate only in its approval state."""

    reviewed_manifest_path = reviewed_dir / "manifest.json"
    if not reviewed_manifest_path.is_file():
        return [f"Reviewed candidate has no manifest: {reviewed_manifest_path}"]
    reviewed = json.loads(reviewed_manifest_path.read_text())
    errors = []
    if reviewed["version"] != manifest["version"]:
        errors.append(f"Reviewed candidate is {reviewed['version']}, not {manifest['version']}.")
    if set(reviewed["tables"]) != set(manifest["tables"]):
        errors.append("Reviewed candidate has a different set of tables.")
        return errors
    for name, table in manifest["tables"].items():
        old = reviewed["tables"][name]
        if old["parquet"]["sha256"] != table["parquet"]["sha256"]:
            errors.append(f"{name} differs from the reviewed candidate; get the new build reviewed.")
        if old["columns"] != table["columns"] or old["row_count"] != table["row_count"]:
            errors.append(f"{name} schema or row count differs from the reviewed candidate.")
        if old.get("documented_null_exceptions") != table.get("documented_null_exceptions"):
            errors.append(f"{name} null exceptions differ from the reviewed candidate.")
    return errors


def check_release(
    release_dir: Path, version: str, tag: str, prior_dir: Path, project_dir: Path,
    reviewed_dir: Path | None = None, today: datetime | None = None,
) -> list[str]:
    """Return every reason the directory is not ready to upload; an empty list means ready."""

    today = today or datetime.now(timezone.utc)
    manifest_path = release_dir / "manifest.json"
    if not manifest_path.is_file():
        return [f"Missing manifest: {manifest_path}"]
    manifest = json.loads(manifest_path.read_text())
    prior_manifest_path = prior_dir / "manifest.json"
    if not prior_manifest_path.is_file():
        return [f"Missing prior manifest: {prior_manifest_path}"]
    prior_manifest = json.loads(prior_manifest_path.read_text())
    contract = yaml.safe_load((project_dir / "config" / "tables.yml").read_text())
    citation = read_citation(release_dir / "CITATION.cff")
    prior_citation = read_citation(prior_dir / "CITATION.cff")

    errors: list[str] = []
    if release_dir.resolve() == prior_dir.resolve():
        errors.append("The release directory is the prior release.")

    # Every place the version is written must say the same thing.
    named = {
        "tag": tag,
        "directory name": release_dir.resolve().name,
        "manifest.json": manifest.get("version"),
        "config/tables.yml": contract["release"]["version"],
        "CITATION.cff": str(citation.get("version")),
    }
    for where, value in named.items():
        if value != version:
            errors.append(f"Version mismatch: {where} says {value!r}, expected {version!r}.")
    errors.extend(naming_errors(version, prior_manifest.get("version"), today))
    errors.extend(changelog_errors(project_dir / "CHANGELOG.md", version))

    # The citation must point at the new record, never the version it follows.
    prior_record = doi_record_id(prior_citation.get("doi"))
    citation_text = (release_dir / "CITATION.cff").read_text() if (release_dir / "CITATION.cff").is_file() else ""
    if not doi_record_id(citation.get("doi")):
        errors.append("CITATION.cff has no Zenodo DOI; reserve the new version's DOI on Zenodo first.")
    elif prior_record and prior_record in citation_text:
        errors.append(f"CITATION.cff still refers to the prior version's record {prior_record}.")
    project_citation = project_dir / "CITATION.cff"
    if citation_text and project_citation.is_file() and project_citation.read_text() != citation_text:
        errors.append("The uploaded CITATION.cff differs from the committed public-cbsa-panel/CITATION.cff.")

    # Approval is recorded by committing the contract status change, then rebuilding.
    if manifest.get("contract_status") != APPROVED:
        errors.append(f"manifest.json status is {manifest.get('contract_status')!r}, not {APPROVED!r}.")
    if contract["release"].get("status") != APPROVED:
        errors.append(f"config/tables.yml status is {contract['release'].get('status')!r}, not {APPROVED!r}.")

    errors.extend(file_set_errors(release_dir, manifest))
    errors.extend(hash_errors(release_dir, manifest))
    errors.extend(bundled_manifest_errors(release_dir, manifest))
    if reviewed_dir is not None:
        errors.extend(reviewed_candidate_errors(release_dir, manifest, reviewed_dir))
    return errors


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--release-dir", required=True, type=Path, help="The exact directory to upload.")
    parser.add_argument("--version", required=True, help="Zenodo version name, e.g. v2026.2.")
    parser.add_argument("--tag", required=True, help="The GitHub release tag for this version.")
    parser.add_argument("--prior-dir", required=True, type=Path, help="A download of the prior published version.")
    parser.add_argument("--reviewed-candidate", type=Path, help="The candidate directory Dan approved.")
    args = parser.parse_args()
    errors = check_release(
        args.release_dir, args.version, args.tag, args.prior_dir,
        Path(__file__).resolve().parents[1], args.reviewed_candidate,
    )
    if errors:
        raise SystemExit("Not ready to upload:\n- " + "\n- ".join(errors))
    print(f"{args.release_dir} is ready to upload as {args.version}.")


if __name__ == "__main__":
    main()
