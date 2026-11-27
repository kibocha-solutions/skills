Harmonized `.agents` storage and rulings/memory, added Maestro parent/child sessions and mandatory `goal.md`, and updated Coordinator to tool-adaptive `60m`/`30m` heartbeat with browser usage fallback.

## Completed Changes

1. **`AGENTS.md`**: Updated Sections 10.1 and 13.2 to reference the tool-adaptive `60m`/`30m` heartbeat and worker/sub-agent user channel override while staying at 2,498 words (< 2,500 limit).
2. **`coordinator/`**: Updated `SKILL.md`, `references/heartbeat-and-wake.md`, `references/delegation.md`, `assets/heartbeat-prompts.md`, `examples/coordination.md`, and `evals/evals.json` with:
   - Worker (separate thread/chat) vs. sub-agent (internal sub-agent) clarity and explicit user channel override.
   - `60m` messaging-first safety heartbeat vs. `30m` polling heartbeat, plus `90m-120m` exclusively user-blocked wake.
   - Tool-first scheduler discovery and adaptation matrix (recurring-only kill-on-wake for one-shot wakes; single-fire-only agent re-arms on every beat).
   - Minimum per-beat/per-wake verification checklist (Maestro priority read, direction check, skill-violation audit, worker orchestration including parallel dispatch while one worker waits on user).
   - Three-tier usage-limit fallback (tool/CLI -> sub-agent/worker web search + local browser dashboard -> graceful continuation).
3. **`maestro/`**: Updated `SKILL.md`, `references/brain-conventions.md`, `references/session-lifecycle.md`, `references/goal-protocol.md`, `references/memory-conventions.md`, and `scripts/sessions.py` with nested `children/`, parent `DONE` close guard, mandatory `goal.md`, anti-summary standard, 1-to-5 reading priority, and rewrite-in-place `.agents/rulings/` with summarized `## Change Log` tables.
4. **`steward/`**: Updated `SKILL.md`, `references/decision-rules.md`, and `scripts/steward.py` with `cache` store kind (30d retention) and `<repo>/.agents/` hygiene checks (`MEMORY.md` <= 150 lines, orphan handoffs, untracked non-standard directories).
5. **`.agents/`**: Migrated rulings to `.agents/rulings/R-001`..`R-003` with summarized change logs, removed migrated files from `.agents/memory/`, and rewrote `.agents/MEMORY.md` in unified Tier-2 format.
