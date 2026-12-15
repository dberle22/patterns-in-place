# Work Log

**Status:** Active
**Updated:** 2026-12-15

A dated running log of what changed, newest date first: the place to look when picking work back up. Open work is on the Backlog.md board; the summary of finished work by initiative is [WORK_HISTORY.md](WORK_HISTORY.md).

## How entries get here

- **Task finished (automatic).** When a task moves to Done, from the CLI, the board or the web UI, Backlog.md runs [scripts/worklog_hook.py](../scripts/worklog_hook.py), which adds a line under today's date with the task's title, initiative and final summary. Write a good final summary and the entry writes itself.
- **Session (by hand).** At the end of a working session, add a session line under the date: what changed, with task IDs. Add **Come back to** lines for anything left open that isn't a task yet: a question, a follow-up session, a loose end.

```markdown
## YYYY-MM-DD

- **Session:** What changed, in a sentence or two (pip-N, pip-M).
  - **Come back to:** Something left open, and why it matters.
- **PIP-N Done:** Title (Initiative). Final summary.   ← added by the hook
```

When a "come back to" item becomes a task, add its ID to the line rather than deleting it.

---

<!-- Entries below, newest date first. The Backlog.md hook adds task lines here. -->

## 2026-12-15

- **Session:** Wrote [WORK_HISTORY.md](WORK_HISTORY.md), a record of finished work since May by initiative. Updated [CONVENTIONS.md](CONVENTIONS.md) so build plans link Backlog.md tasks instead of carrying checkbox lists. Moved Stoop's frozen sprint backlog onto the board as paused tasks: pip-60 (v2 planning, promoted from draft-46) gates pip-61 to pip-81 across six Stoop milestones. Started this log and the hook that writes to it.
  - **Come back to:** pip-39 (engine plan reconciliation) is in Review, waiting on Dan.
  - **Come back to:** Step 5 of the Backlog.md setup, slimming STATUS.md and ROADMAP.md so they point at board filters.

## 2026-12-14

- **Session:** Parked Stoop ([decision](decisions/2026-12_park-stoop.md)) and added the December architecture and work-plan reviews ([review/](review/)). Set up Backlog.md (task prefix `pip`, a Review status, one label per area, initiatives as projects) and moved every plan's open work onto it in three batches: pip-1 to pip-59 plus pip-4.1 to pip-4.4, 47 drafts and 8 milestones. Reconciled the engine build plans with what their consumers delivered (pip-39, now in Review).
  - **Come back to:** Chart a Day posting cadence and platforms, as its own session before the first posts go out. The roadmap default is Bluesky first, X after 30 posts (pip-44).
  - **Come back to:** A full review of the IRS migration source before it goes into the warehouse: suppression of pairs under 20 returns, the October direction fix, county totals against pairs (pip-4.3, pip-9).
  - **Come back to:** A release calendar for upstream sources (ACS, BEA, HUD FMR, delineations), feeding the panel release schedule and the vintage check (pip-19).
  - **Come back to:** Revisit data sources and new data, once posts are going.
