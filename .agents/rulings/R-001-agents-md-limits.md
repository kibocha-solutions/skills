---
id: R-001
title: AGENTS.md word limit, numbering, and heartbeat routing
scope: AGENTS.md, coordinator, maestro
status: active
decided_at: 2026-11-27
source_session: 2026-11-27-1540-agents-maestro-coordinator-overhaul
---

## Ruling

1. Keep `AGENTS.md` strictly below 2,500 words (enforced by `tools/validate-all.sh` and `skill-creator/references/skill-authoring-standard.md`), with zero U+2014 em dashes.
2. Preserve Sections 3 through 11 numbering so cross-references in `documentation`, `legalese`, `communications`, `pdf`, and `doc-coauthoring` remain accurate.
3. Omit hard-coded usage percentage thresholds from `AGENTS.md` Section 10; keep `95%` 5-hour and `98%` weekly thresholds exclusively in `coordinator/SKILL.md` and `coordinator/references/heartbeat-and-wake.md`.
4. Route external correspondence to `communications/SKILL.md` (Section 9.14), controlled pause to `coordinator/references/heartbeat-and-wake.md` (Section 10.2), stewardship to `steward/SKILL.md` (Sections 7.6 and 13.4), and tool-adaptive heartbeat (`60m` with worker messaging, `30m` otherwise, `90-120m` when exclusively user-blocked) to `coordinator/SKILL.md` (Section 13.2).

## Change Log

| Date | Previous Position | New Position | Reason |
| :--- | :--- | :--- | :--- |
| 2026-11-18 | Initial ruling (`1m->3m->5m->12m->15m->30m` graduating wake timer) | Same word cap and numbering; Section 13.2 routed graduating timer | Separated thresholds from `AGENTS.md` |
| 2026-11-27 | Graduating wake timer (`1m..30m`) in Section 13.2 | Tool-adaptive `60m` (messaging-first) / `30m` (polling) heartbeat with user channel override | Avoid narrow timer rigidity and reduce beat overhead |
