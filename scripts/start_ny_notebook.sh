#!/usr/bin/env bash

# Resolve the uv project from the launcher location so notebook paths can be
# passed relative to the terminal's current directory.
#
# Example from the repo root:
# ./scripts/start_ny_notebook.sh \
#   metro-deep-dive-program/issues/ny_state/rankings_and_analyses/growth/GROWTH_EXPLORATION.py
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ny_project="$repo_root/metro-deep-dive-program/issues/ny_state"

if [[ $# -eq 0 ]]; then
  printf 'Usage: %s path/to/notebook.py\n' "$0" >&2
  exit 2
fi

exec uv run --locked --project "$ny_project" marimo edit "$@"
