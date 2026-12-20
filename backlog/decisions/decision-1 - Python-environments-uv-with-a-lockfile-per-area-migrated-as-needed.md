---
id: decision-1
title: 'Python environments: uv with a lockfile per area, migrated as needed'
date: '2026-12-20T13:09:17Z'
status: proposed
---
## Context

<!-- SECTION:CONTEXT:BEGIN -->
On 2026-12-20 the new machine had none of the three .venv folders (.venv-marimo, .venv312, area-explorer/.venv). They could not be rebuilt exactly, because the repo has only unpinned requirements.txt files and no lockfiles. The three environments exist because areas pin different pandas versions (2.2 against 3), so a single shared environment is not possible without a migration.
<!-- SECTION:CONTEXT:END -->

## Decision

<!-- SECTION:DECISION:BEGIN -->
Use uv. Each area that needs Python gets its own pyproject.toml and a committed uv.lock, and is set up with uv sync. Areas move to uv when work in them resumes, not all at once: the public CBSA panel build first (pip-82), then Chart a Day and the NY series when that work restarts. Keep separate environments where library versions conflict.
<!-- SECTION:DECISION:END -->

## Consequences

<!-- SECTION:CONSEQUENCES:BEGIN -->
A lost or new machine rebuilds an area with one command and gets the same versions. The root README Python environments section is updated as each area moves. Areas not yet moved keep their requirements.txt until their turn.
<!-- SECTION:CONSEQUENCES:END -->

## Alternatives

<!-- SECTION:ALTERNATIVES:BEGIN -->
Rebuild the three .venv folders from the unpinned requirements files: fast, but just as fragile next time. One environment for the whole repo: blocked by the pandas 2.2 against 3 split.
<!-- SECTION:ALTERNATIVES:END -->

