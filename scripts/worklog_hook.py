#!/usr/bin/env python3
"""Add a docs/WORKLOG.md entry when a Backlog.md task moves to Done.

Backlog.md runs this through `onStatusChange` in backlog/config.yml after any
status change, from the CLI, the board or the web UI. It sets TASK_ID,
OLD_STATUS, NEW_STATUS and TASK_TITLE. Other status changes are ignored.

The entry goes under today's date heading (newest date first) with the task's
title, initiative and the first paragraph of its final summary. A task already
logged as Done today is not logged twice. The script always exits 0 so it can
never block a status change.

Test without touching the real log:
  WORKLOG_PATH=/tmp/WORKLOG.md TASK_ID=PIP-39 NEW_STATUS=Done \
    TASK_TITLE="..." python3 scripts/worklog_hook.py
"""

import datetime
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARKER = "<!-- Entries below, newest date first. The Backlog.md hook adds task lines here. -->"


def task_details(task_id):
    """Return (project, summary) from the task's markdown file, if found."""
    pattern = re.compile(rf"^{re.escape(task_id)} - .*\.md$", re.IGNORECASE)
    for folder in ("tasks", "completed"):
        d = ROOT / "backlog" / folder
        if not d.is_dir():
            continue
        for f in d.iterdir():
            if pattern.match(f.name):
                text = f.read_text(encoding="utf-8")
                m = re.search(r"^project:\s*['\"]?(.+?)['\"]?\s*$", text, re.MULTILINE)
                project = m.group(1) if m else ""
                m = re.search(
                    r"<!-- SECTION:FINAL_SUMMARY:BEGIN -->(.*?)<!-- SECTION:FINAL_SUMMARY:END -->",
                    text,
                    re.DOTALL,
                )
                summary = ""
                if m:
                    first = m.group(1).strip().split("\n\n")[0]
                    summary = " ".join(first.split())
                return project, summary
    return "", ""


def main():
    if os.environ.get("NEW_STATUS", "").strip().lower() != "done":
        return
    task_id = os.environ.get("TASK_ID", "").strip().upper()
    if not task_id:
        return
    title = os.environ.get("TASK_TITLE", "").strip()
    log = Path(os.environ.get("WORKLOG_PATH") or ROOT / "docs" / "WORKLOG.md")
    if not log.is_file():
        print(f"worklog hook: {log} not found, nothing logged", file=sys.stderr)
        return

    project, summary = task_details(task_id)
    line = f"- **{task_id} Done:** {title}"
    if project:
        line += f" ({project})"
    line += f". {summary}" if summary else ". No final summary recorded."

    text = log.read_text(encoding="utf-8")
    if MARKER not in text:
        print("worklog hook: entries marker missing from WORKLOG.md, nothing logged", file=sys.stderr)
        return
    head, body = text.split(MARKER, 1)
    today = datetime.date.today().isoformat()
    heading = f"## {today}"

    lines = body.lstrip("\n").split("\n")
    if lines and lines[0].strip() == heading:
        # Find the end of today's block: the next date heading.
        end = next((i for i in range(1, len(lines)) if lines[i].startswith("## ")), len(lines))
        block = lines[:end]
        if any(l.startswith(f"- **{task_id} Done:**") for l in block):
            return
        while end > 1 and lines[end - 1].strip() == "":
            end -= 1
        lines[end:end] = [line]
        new_body = "\n".join(lines)
    else:
        new_body = f"{heading}\n\n{line}\n\n" + "\n".join(lines)
    log.write_text(f"{head}{MARKER}\n\n{new_body.rstrip()}\n", encoding="utf-8")
    print(f"worklog hook: logged {task_id} in {log.relative_to(ROOT) if log.is_relative_to(ROOT) else log}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # never block a status change
        print(f"worklog hook: {exc}", file=sys.stderr)
    sys.exit(0)
