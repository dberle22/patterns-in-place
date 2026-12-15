---
id: PIP-9
title: 'N11: rebuild IRS net migration from county totals and rerun frames and peers'
status: To Do
assignee: []
created_date: '2026-12-15T00:13:17Z'
updated_date: '2026-12-15T00:24:33Z'
labels:
  - foundations
  - mdd-program
dependencies:
  - PIP-4.3
documentation:
  - metro-deep-dive-program/issues/NATIONAL_FOLLOWUPS.md
  - metro-deep-dive-program/issues/ny_state/upstate_downstate_repo_context.md
priority: medium
type: bug
project: Foundations
ordinal: 13000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
IRS suppresses county pairs under 20 returns, so irs_net_migration_rate and irs_net_agi undercount moves for every metro and can have the wrong sign (Albany: +1,478 a year on pairs vs -1,491 on county totals). Both are Intelligence frame and peer inputs, so peer lists may be off. Epic 4c stages the totals; this is the bigger second half, kept on the foundations roadmap rather than in the growth piece.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 irs_net_migration_rate and irs_net_agi are rebuilt from the IRS county totals for metros and counties
- [ ] #2 The Intelligence frames that use IRS metrics are rerun and peer list changes are reviewed, including the effect on growth ranking peers (K.6)
- [ ] #3 N11 is moved to Done in NATIONAL_FOLLOWUPS.md and the open issues row in the repo context is removed
<!-- AC:END -->
