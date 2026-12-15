# Stoop is parked

**Date:** 2026-12-14
**Source:** Dan, during the December 2026 architecture review (`docs/review/`)

## Decision

Stoop is formally parked. It stays Paused: Stoop Explore v1 remains live, and no new Stoop work is planned. It can come back when there is a reason to restart it.

## Why

The platform's work is being organized into three product lines: a question engine (Chart a Day and the chatbot), long-form analysis (the New York series), and data releases with dashboards. Stoop doesn't fit any of them. It is a consumer app for NYC neighborhoods with its own database, separate from the shared warehouse. Dan likes the idea a lot, so it is parked rather than dropped.

## What it means

- Don't start Stoop work unless Dan asks for it. Its status label stays Paused, per `docs/CONVENTIONS.md`.
- Its code, docs and database stay where they are. Nothing is archived or deleted.
- On return, start with v2 planning ([current_backlog.md](../../stoop/docs/planning/current_backlog.md)). The open blockers are unchanged: a shared Points pipeline for new markets, and a product decision for Search.
