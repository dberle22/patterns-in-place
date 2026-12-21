#!/usr/bin/env python3
"""Compare a candidate Metro & Micro Panel release with the release it follows.

The builder's prior-manifest gate only says *that* a schema or row count changed. This script
says *what* changed, for the human review that every immutable version needs: tables, columns,
types, row counts, documented null exceptions and source vintages from the two manifests; then,
from the Parquet files, per-column coverage overall and by year, and a key-matched count of
cells whose value differs in columns both releases publish.

It reads only public release artifacts, so the prior release can be a fresh download of the
published record. It never writes into either release directory.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import duckdb


EXAMPLE_LIMIT = 5


def read_manifest(release_dir: Path) -> dict[str, Any]:
    path = release_dir / "manifest.json"
    if not path.is_file():
        raise ValueError(f"Missing manifest: {path}")
    return json.loads(path.read_text())


def quote_identifier(name: str) -> str:
    return f'"{name.replace(chr(34), chr(34) * 2)}"'


def column_map(table_manifest: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {column["name"]: column for column in table_manifest["columns"]}


def schema_lines(name: str, prior: dict[str, Any], candidate: dict[str, Any]) -> list[str]:
    """Describe column additions, removals, order, type and vintage changes for one table."""

    prior_columns = [column["name"] for column in prior["columns"]]
    candidate_columns = [column["name"] for column in candidate["columns"]]
    prior_by_name, candidate_by_name = column_map(prior), column_map(candidate)
    added = [column for column in candidate_columns if column not in prior_by_name]
    removed = [column for column in prior_columns if column not in candidate_by_name]
    lines = []
    if added:
        lines.append(f"- Added ({len(added)}): " + ", ".join(f"`{column}`" for column in added))
    if removed:
        lines.append(f"- **Removed ({len(removed)})**: " + ", ".join(f"`{column}`" for column in removed))
    # Order matters to anyone selecting by position, so report it even when the set is unchanged.
    kept_prior_order = [column for column in prior_columns if column in candidate_by_name]
    kept_candidate_order = [column for column in candidate_columns if column in prior_by_name]
    moved = [
        column for index, column in enumerate(candidate_columns)
        if column in prior_by_name and prior_columns.index(column) != index
    ]
    if kept_prior_order != kept_candidate_order:
        lines.append("- **Carried-over columns change relative order.**")
    elif moved:
        lines.append(
            f"- Carried-over columns keep their relative order, but {len(moved)} change position: "
            + ", ".join(f"`{column}`" for column in moved)
        )
    for column in kept_candidate_order:
        old, new = prior_by_name[column], candidate_by_name[column]
        if old.get("type") != new.get("type"):
            lines.append(f"- **Type change** `{column}`: {old.get('type')} → {new.get('type')}")
        if old.get("source_vintage") != new.get("source_vintage"):
            lines.append(
                f"- Source vintage `{column}`: {old.get('source_vintage')} → {new.get('source_vintage')}"
            )
        if old.get("private_source_column") != new.get("private_source_column"):
            lines.append(
                f"- Private source `{column}`: {old.get('private_source_column')} → "
                f"{new.get('private_source_column')}"
            )
    if prior.get("primary_key") != candidate.get("primary_key"):
        lines.append(f"- **Primary key**: {prior.get('primary_key')} → {candidate.get('primary_key')}")
    old_exceptions = prior.get("documented_null_exceptions", [])
    new_exceptions = candidate.get("documented_null_exceptions", [])
    for exception in new_exceptions:
        if exception not in old_exceptions:
            key = ", ".join(f"{field} = {value}" for field, value in exception["key"].items())
            lines.append(
                f"- New documented null exception ({key}): "
                + ", ".join(f"`{column}`" for column in exception["columns"])
            )
    for exception in old_exceptions:
        if exception not in new_exceptions:
            lines.append(f"- Documented null exception removed: {exception['key']}")
    return lines


def non_null_counts(
    connection: duckdb.DuckDBPyConnection, relation: str, columns: list[str], by_year: bool
) -> dict[Any, dict[str, int]]:
    """Return non-null counts per column, keyed by year (or by None for the whole table)."""

    selects = ", ".join(f"count({quote_identifier(column)})" for column in columns)
    if by_year:
        rows = connection.execute(
            f"SELECT year, count(*), {selects} FROM {relation} GROUP BY year ORDER BY year"
        ).fetchall()
    else:
        rows = [(None, *connection.execute(f"SELECT count(*), {selects} FROM {relation}").fetchone())]
    return {
        row[0]: {"__rows__": row[1], **dict(zip(columns, row[2:]))}
        for row in rows
    }


def coverage_lines(
    connection: duckdb.DuckDBPyConnection, name: str, prior: dict[str, Any], candidate: dict[str, Any]
) -> list[str]:
    """Show where per-column coverage changed; columns with identical coverage are summarised."""

    prior_columns = [column["name"] for column in prior["columns"]]
    candidate_columns = [column["name"] for column in candidate["columns"]]
    shared = [column for column in candidate_columns if column in prior_columns]
    added = [column for column in candidate_columns if column not in prior_columns]
    has_year = "year" in shared
    old_total = non_null_counts(connection, "prior_t", shared, False)[None]
    new_total = non_null_counts(connection, "candidate_t", candidate_columns, False)[None]

    lines = ["| Column | Prior non-null | Candidate non-null | Change |", "| --- | ---: | ---: | ---: |"]
    changed = [column for column in shared if old_total[column] != new_total[column]]
    for column in changed:
        delta = new_total[column] - old_total[column]
        lines.append(f"| `{column}` | {old_total[column]} | {new_total[column]} | {delta:+d} |")
    for column in added:
        lines.append(f"| `{column}` (new) | — | {new_total[column]} | — |")
    unchanged = len(shared) - len(changed)
    if changed or added:
        lines.append("")
    else:
        lines = []
    lines.append(f"{unchanged} of {len(shared)} carried-over columns have identical non-null counts.")
    lines.append("")

    if has_year and changed:
        old_years = non_null_counts(connection, "prior_t", changed, True)
        new_years = non_null_counts(connection, "candidate_t", changed, True)
        years = sorted(set(old_years) | set(new_years))
        lines.extend(["Changed columns by year (prior → candidate), years with a difference only:", ""])
        lines.append("| Year | " + " | ".join(f"`{column}`" for column in changed) + " |")
        lines.append("| ---: | " + " | ".join("---:" for _ in changed) + " |")
        for year in years:
            old = old_years.get(year, {})
            new = new_years.get(year, {})
            if all(old.get(column, 0) == new.get(column, 0) for column in changed):
                continue
            cells = [f"{old.get(column, 0)} → {new.get(column, 0)}" for column in changed]
            lines.append(f"| {year} | " + " | ".join(cells) + " |")
        lines.append("")
    if has_year:
        old_rows = non_null_counts(connection, "prior_t", [], True)
        new_rows = non_null_counts(connection, "candidate_t", [], True)
        if {year: counts["__rows__"] for year, counts in old_rows.items()} != {
            year: counts["__rows__"] for year, counts in new_rows.items()
        }:
            lines.extend(["Rows by year (prior → candidate):", "", "| Year | Rows |", "| ---: | ---: |"])
            for year in sorted(set(old_rows) | set(new_rows)):
                lines.append(
                    f"| {year} | {old_rows.get(year, {}).get('__rows__', 0)} → "
                    f"{new_rows.get(year, {}).get('__rows__', 0)} |"
                )
            lines.append("")
    return lines


def exception_predicate(candidate: dict[str, Any], alias: str) -> str:
    """SQL that is true on rows a candidate's documented null exceptions name."""

    clauses = []
    for exception in candidate.get("documented_null_exceptions", []):
        parts = [
            f"CAST({alias}.{quote_identifier(field)} AS VARCHAR) = '{str(value).replace(chr(39), chr(39) * 2)}'"
            for field, value in exception["key"].items()
        ]
        clauses.append("(" + " AND ".join(parts) + ")")
    return "(" + " OR ".join(clauses) + ")" if clauses else "FALSE"


def value_lines(
    connection: duckdb.DuckDBPyConnection, name: str, prior: dict[str, Any], candidate: dict[str, Any]
) -> tuple[list[str], int]:
    """Match rows on the primary key and count changed cells in carried-over columns.

    Returns the report lines and the number of changed cells outside documented exception rows,
    the figure a reviewer most needs when a changelog says carried-over values are unchanged.
    """

    key = candidate["primary_key"]
    prior_columns = {column["name"] for column in prior["columns"]}
    if not set(key) <= prior_columns or prior.get("primary_key") != key:
        return ["Primary key differs from the prior release; value comparison skipped.", ""], 0
    shared = [
        column["name"] for column in candidate["columns"]
        if column["name"] in prior_columns and column["name"] not in key
    ]
    join = " AND ".join(f"p.{quote_identifier(k)} = c.{quote_identifier(k)}" for k in key)
    key_list = ", ".join(quote_identifier(k) for k in key)
    only_prior = connection.execute(
        f"SELECT count(*) FROM (SELECT {key_list} FROM prior_t EXCEPT SELECT {key_list} FROM candidate_t)"
    ).fetchone()[0]
    only_candidate = connection.execute(
        f"SELECT count(*) FROM (SELECT {key_list} FROM candidate_t EXCEPT SELECT {key_list} FROM prior_t)"
    ).fetchone()[0]
    lines = [
        f"Rows matched on ({', '.join(key)}): only in prior {only_prior}, only in candidate {only_candidate}.",
        "",
    ]
    in_exception = exception_predicate(candidate, "c")
    changed_rows = []
    outside_total = 0
    for column in shared:
        q = quote_identifier(column)
        inside, outside = connection.execute(
            f"SELECT count(*) FILTER (WHERE {in_exception}), count(*) FILTER (WHERE NOT {in_exception}) "
            f"FROM prior_t p JOIN candidate_t c ON {join} WHERE p.{q} IS DISTINCT FROM c.{q}"
        ).fetchone()
        if inside or outside:
            examples = connection.execute(
                f"SELECT {', '.join(f'c.{quote_identifier(k)}' for k in key)}, p.{q}, c.{q} "
                f"FROM prior_t p JOIN candidate_t c ON {join} WHERE p.{q} IS DISTINCT FROM c.{q} "
                f"ORDER BY {', '.join(f'c.{quote_identifier(k)}' for k in key)} LIMIT {EXAMPLE_LIMIT}"
            ).fetchall()
            sample = "; ".join(
                "/".join(str(part) for part in row[: len(key)]) + f": {row[-2]!r} → {row[-1]!r}"
                for row in examples
            )
            changed_rows.append(f"| `{column}` | {inside} | {outside} | {sample} |")
            outside_total += outside
    if changed_rows:
        lines.extend([
            "| Column | Changed cells in documented exception rows | Changed cells elsewhere | Examples (key: prior → candidate) |",
            "| --- | ---: | ---: | --- |",
            *changed_rows,
            "",
        ])
    lines.append(
        f"{len(shared) - len(changed_rows)} of {len(shared)} carried-over non-key columns are "
        "identical in every matched row."
    )
    lines.append("")
    return lines, outside_total


def compare_releases(prior_dir: Path, candidate_dir: Path) -> tuple[str, dict[str, Any]]:
    """Return the Markdown diff and a summary dictionary for tests and callers."""

    prior_manifest, candidate_manifest = read_manifest(prior_dir), read_manifest(candidate_dir)
    lines = [
        f"# Release comparison: {candidate_manifest['version']} against {prior_manifest['version']}",
        "",
        f"- Prior: `{prior_manifest['version']}` ({prior_manifest.get('contract_status')}), "
        f"generated {prior_manifest.get('generated_at_utc')}",
        f"- Candidate: `{candidate_manifest['version']}` ({candidate_manifest.get('contract_status')}), "
        f"generated {candidate_manifest.get('generated_at_utc')}",
        "",
    ]
    summary: dict[str, Any] = {"tables": {}, "value_changes_outside_exceptions": 0}
    prior_tables, candidate_tables = prior_manifest["tables"], candidate_manifest["tables"]
    for name in candidate_tables:
        if name not in prior_tables:
            lines.extend([f"## {name} (new table)", "", f"Rows: {candidate_tables[name]['row_count']}", ""])
    for name in prior_tables:
        if name not in candidate_tables:
            lines.extend([f"## {name} (**removed**)", ""])

    with duckdb.connect() as connection:
        for name, candidate in candidate_tables.items():
            prior = prior_tables.get(name)
            if prior is None:
                continue
            lines.extend([f"## {name}", ""])
            row_delta = candidate["row_count"] - prior["row_count"]
            lines.append(
                f"Rows: {prior['row_count']} → {candidate['row_count']} ({row_delta:+d}). "
                f"Columns: {len(prior['columns'])} → {len(candidate['columns'])}."
            )
            lines.append("")
            schema = schema_lines(name, prior, candidate)
            lines.extend(["### Schema", "", *(schema or ["No schema changes."]), ""])

            prior_parquet = prior_dir / prior["parquet"]["file"]
            candidate_parquet = candidate_dir / candidate["parquet"]["file"]
            table_summary = {"row_delta": row_delta, "schema_changes": len(schema)}
            if prior_parquet.is_file() and candidate_parquet.is_file():
                # The relation API takes the path as a value, so no path is spliced into SQL.
                connection.read_parquet(str(prior_parquet)).create_view("prior_t", replace=True)
                connection.read_parquet(str(candidate_parquet)).create_view("candidate_t", replace=True)
                lines.extend(["### Coverage", "", *coverage_lines(connection, name, prior, candidate)])
                values, outside = value_lines(connection, name, prior, candidate)
                lines.extend(["### Values in carried-over columns", "", *values])
                table_summary["value_changes_outside_exceptions"] = outside
                summary["value_changes_outside_exceptions"] += outside
            else:
                lines.extend(["Parquet files not present in both directories; data comparison skipped.", ""])
            summary["tables"][name] = table_summary
    return "\n".join(lines), summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prior", required=True, type=Path, help="Prior release directory, e.g. a Zenodo download.")
    parser.add_argument("--candidate", required=True, type=Path, help="Candidate release directory.")
    parser.add_argument("--report", type=Path, help="Write the Markdown diff here instead of standard output.")
    args = parser.parse_args()
    for release_dir in (args.prior, args.candidate):
        if args.report and args.report.resolve().parent == release_dir.resolve():
            raise ValueError("Write the report outside both release directories; they are upload sets.")
    report, _ = compare_releases(args.prior, args.candidate)
    if args.report:
        args.report.write_text(report + "\n")
        print(f"Comparison written to {args.report}")
    else:
        print(report)


if __name__ == "__main__":
    main()
