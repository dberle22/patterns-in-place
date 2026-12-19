# AGENTS.md

Behavioral guidelines for AI coding agents working in this repo. Merge with task-specific instructions as needed.

**Tradeoff:** These guidelines bias toward caution over speed. For trivial tasks, use judgment.

---

## 1. Think Before Coding

**Don't assume. Don't hide confusion. Surface tradeoffs.**

Before implementing:
- State your assumptions explicitly. If uncertain, ask.
- If multiple interpretations exist, present them — don't pick silently.
- If a simpler approach exists, say so. Push back when warranted.
- If something is unclear, stop. Name what's confusing. Ask.

---

## 2. Simplicity First

**Minimum code that solves the problem. Nothing speculative.**

- No features beyond what was asked.
- No abstractions for single-use code.
- No "flexibility" or "configurability" that wasn't requested.
- No error handling for impossible scenarios.
- If you write 200 lines and it could be 50, rewrite it.

Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.

---

## 3. Surgical Changes

**Touch only what you must. Clean up only your own mess.**

When editing existing code:
- Don't "improve" adjacent code, comments, or formatting.
- Don't refactor things that aren't broken.
- Match existing style, even if you'd do it differently.
- If you notice unrelated dead code, mention it — don't delete it.

When your changes create orphans:
- Remove imports/variables/functions that YOUR changes made unused.
- Don't remove pre-existing dead code unless asked.

The test: every changed line should trace directly to the user's request.

---

## 4. Goal-Driven Execution

**Define success criteria. Loop until verified.**

Transform tasks into verifiable goals:
- "Add validation" → "Write tests for invalid inputs, then make them pass"
- "Fix the bug" → "Write a test that reproduces it, then make it pass"
- "Refactor X" → "Ensure tests pass before and after"

For multi-step tasks, state a brief plan:
```
1. [Step] → verify: [check]
2. [Step] → verify: [check]
3. [Step] → verify: [check]
```

---

## 5. Track Work in Backlog.md

**Tasks live in Backlog.md; plans hold the design.**

- Task progress is tracked in Backlog.md (`backlog/`), using the workflow in the Backlog.md block at the end of this file. Add any unplanned tasks the work required as new tasks.
- Work is organized in four levels:
  - **Initiative**: a large body of work, such as NY Series, Foundations or Chart a Day. Set it as the task's `--project`; the list is in `backlog/config.yml`.
  - **Epic**: a major deliverable, such as one article or one release. It is a milestone (`-m`).
  - **Task**: a building block, about one working session or PR, with acceptance criteria.
  - **Acceptance criteria**: the small checks inside a task, ticked with `--check-ac`. Use subtasks (`-p`) only when a task splits into pieces reviewed separately.
- Label each task with the folder area it touches (`mdd-program`, `panel`, `foundations`, and so on); a task can carry more than one.
- Build plans and specs keep the design, method and rationale. Don't add new checkbox task lists to them; create Backlog.md tasks and link them from the plan instead. Plans not yet migrated keep their checklists until they are.
- Moving a task to Done adds its entry to `docs/WORKLOG.md` automatically, from the task's final summary (a Backlog.md hook runs `scripts/worklog_hook.py`), so write the final summary as the record. At the end of a working session, add a **Session** line under today's date by hand: what changed, with task IDs, plus **Come back to** lines for anything left open that isn't a task yet.
- When a milestone closes, or a task delivers something someone will look for later, add a line to `docs/WORK_HISTORY.md` under its initiative.

When creating or editing docs, follow `docs/CONVENTIONS.md`: doc type names, the status header, the README sections and the archive rules. Apply them to old docs only as you touch them.

---

## 5.1 ETL Workflow Commands

**Build data layer work one step at a time.**

When adding a new source or table:
- Stage first. Only download, parse, normalize, and land the raw table.
- Inspect staging before writing Silver. Check row counts, columns, obvious nulls, and source quirks first.
- Keep staging source-faithful. Do tract/backbone validation, geographic joins, and contract enforcement in Silver unless the user asks otherwise.
- Build Silver next. Standardize grain, validate keys, and test joins only after staging looks right.
- Build Gold last. Do not design downstream rollups before the Silver shape is confirmed.
- Update docs and pipeline wiring after the code for that layer is working.
- Do not run parallel DuckDB writes. Materialize staging, Silver, and Gold steps sequentially.

---

## 6. Documentation Safety

**Never write machine-specific absolute paths into committed files.**

Do not hardcode paths like:
- `/Users/<name>/...`
- `/home/<name>/...`
- `C:\Users\<name>\...`
- Local OneDrive, Dropbox, iCloud, Desktop, Documents paths

**Exception — cross-folder references within this monorepo:** When a product folder (e.g. `publisher/`) must reference a sibling folder (e.g. `foundations/visual_library/`), use a `FOUNDATIONS_PATH` or `MONOREPO_ROOT` env var rather than a hardcoded absolute path. Document the expected env var in the folder's README.

Paths that must stay machine-specific, such as the location of the writing vault, go in the gitignored `AGENTS.local.md` and `CLAUDE.local.md` at the repo root. Read them if they exist. Don't copy their contents into committed files.

Use repo-relative paths everywhere else:
- `foundations/etl/create_DB.R`
- `publisher/app/main.py`
- `<monorepo-root>/foundations/visual_library/shared/render`

Before finalizing any documentation change, scan changed markdown, YAML, JSON, SQL, Python, R, and shell files for local absolute paths.

---

## 7. Monorepo Orientation

This is the `patterns-in-place` monorepo. The folder map, each area's status (Active / Paused / Legacy), the canonical DuckDB path and the Python environments are in the root [README.md](README.md). Read it before starting work in an unfamiliar area.

- Don't start new work in a **Paused** area unless asked, and don't build new work in a **Legacy** area (`metro-deep-dive/`); its replacement is `metro-deep-dive-program/`.

**Repo-local agent skills** live in `.codex/skills/` (`chart-question-generator` for chart-a-day backlog ideas, `metro-explorer-section-spec` for explorer section specs). They're written for Codex; other agents can read the `SKILL.md` files directly.

**`foundations/` is a dependency, not a product.** Product folders reference it for the semantic layer, visual library, and DuckDB output. Do not embed copies of foundations assets inside product folders.

Each folder may have its own `README.md` and language-specific tooling (R, Python, etc.). When working in a specific folder, check for a local README before assuming project-wide conventions apply.

## 8. Inline Notes Style

Include inline codes on all .R, .sql, .py files. And any other scripts. We want to be able to understand our code when we come back to it in the future.

When adding inline code comments, prefer richer explanatory notes over terse labels.
Comments should help a human quickly understand:
- what the block is doing
- why it exists
- any important business rule, exclusion, or modeling choice
- how the output of the block is used downstream

Favor section headers and brief walkthrough-style comments in the style of `foundations/etl/silver/acs_age_silver.R`.
Do not comment every line; focus on the parts that would otherwise take time to reason through.

<!-- BACKLOG.MD GUIDELINES START -->
<!-- backlog.md-instructions-version: 1.57.4 -->
<CRITICAL_INSTRUCTION>

## Backlog.md Workflow

This project uses Backlog.md for task and project management.

**At the beginning of each conversation in this project, run `backlog instructions overview` before answering or taking action. Re-read it only if you have not read it yet in the current conversation.**

Use the overview to decide whether to search, read, create, or update Backlog tasks.

Before task lifecycle actions, read the matching detailed guide:
- `backlog instructions task-creation` before creating or splitting tasks
- `backlog instructions task-execution` before planning, changing status or assignee, adding a plan or implementation notes, or implementing task work
- `backlog instructions task-finalization` before checking acceptance criteria, writing final summaries, or moving tasks to terminal statuses

Use `backlog <command> --help` before running unfamiliar commands. Help shows options, fields, and examples.

Do not edit Backlog task, draft, document, decision, or milestone markdown files directly. Use the `backlog` CLI so metadata, relationships, and history stay consistent.

</CRITICAL_INSTRUCTION>
<!-- BACKLOG.MD GUIDELINES END -->
