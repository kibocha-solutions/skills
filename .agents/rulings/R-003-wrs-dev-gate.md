---
id: R-003
title: Writerside developer gate configuration
scope: documentation, wrs
status: active
decided_at: 2026-11-27
source_session: 2026-11-27-1540-agents-maestro-coordinator-overhaul
---

## Ruling

The `wrs` developer gate uses one local key stored in Bitwarden or 1Password, a 21-day rotation with fresh sign-in, and no TOTP (agreed 2026-09-23). Do not re-add extra gate factors without asking the user first.

## Change Log

| Date | Previous Position | New Position | Reason |
| :--- | :--- | :--- | :--- |
| 2026-09-23 | Initial ruling | Single local key, 21-day rotation, no TOTP | User-confirmed simplification |
| 2026-11-27 | Stored in `.agents/memory/wrs-dev-gate.md` | Migrated to `.agents/rulings/R-003-wrs-dev-gate.md` | Harmonized rulings under `.agents/rulings/` |
