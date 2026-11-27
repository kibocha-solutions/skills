---
id: R-002
title: Single-scope 72-word commits and batch destructive-action enumeration
scope: ci-cd, git, multi-repo
status: active
decided_at: 2026-11-27
source_session: 2026-11-27-1540-agents-maestro-coordinator-overhaul
---

## Ruling

1. **Commit messages (single predominant scope, 72-word body cap)**: Every durable commit takes exactly one canonical type and one specific scope (never compound scopes like `feat(a, b): ...`). The body is capped at 72 words in a single prose paragraph focused on the predominant durable change; secondary changes go unmentioned or in one compressed closing sentence. Pull request descriptions are exempt from this 72-word cap.
2. **Batch or irreversible actions spanning multiple repositories**: Always perform a read-only scan, enumerate exact matching targets, exclude `.git/` internals and out-of-scope backups by default, flag ambiguities, and obtain explicit user confirmation before acting, even under a direct instruction.

## Change Log

| Date | Previous Position | New Position | Reason |
| :--- | :--- | :--- | :--- |
| 2026-11-18 | Initial feedback ruling in `.agents/memory/` | Migrated to `.agents/rulings/R-002-commit-and-destructive-discipline.md` | Harmonized rulings under `.agents/rulings/` |
