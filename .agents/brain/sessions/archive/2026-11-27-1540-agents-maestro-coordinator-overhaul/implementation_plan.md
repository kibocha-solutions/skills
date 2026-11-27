# Implementation Plan: AGENTS.md, Coordinator, Maestro, Steward, and .agents Overhaul

## 1. Proposed Changes

1. `[MODIFY]` `AGENTS.md`: Update Sections 10.1 and 13.2 for tool-adaptive 60m/30m heartbeat and worker/sub-agent user override (< 2,500 words).
2. `[MODIFY]` `coordinator/SKILL.md`, `references/heartbeat-and-wake.md`, `references/delegation.md`, `assets/heartbeat-prompts.md`, `examples/coordination.md`, `evals/evals.json`: Implement 60m messaging-first / 30m polling heartbeat, tool-first adaptation matrix, minimum per-beat checklist, worker vs. sub-agent override, and 3-tier browser usage fallback.
3. `[MODIFY]` `maestro/SKILL.md`, `references/brain-conventions.md`, `references/session-lifecycle.md`, `references/goal-protocol.md`, `references/memory-conventions.md`, `scripts/sessions.py`: Implement nested `children/`, mandatory `goal.md`, anti-summary standard, 1-to-5 reading priority, rewrite-in-place `.agents/rulings/` with summarized `## Change Log`, and parent-close guard.
4. `[MODIFY]` `steward/SKILL.md`, `references/decision-rules.md`, `scripts/steward.py`: Add `cache` store kind and `<repo>/.agents/` structural hygiene checks.
5. `[NEW]` `.agents/rulings/R-001-agents-md-limits.md`, `R-002-commit-and-destructive-discipline.md`, `R-003-wrs-dev-gate.md`; `[MODIFY]` `.agents/MEMORY.md`; `[DELETE]` migrated files in `.agents/memory/`.
6. `[VERIFY & DEPLOY]` Run validation, `graphify update .`, archive Maestro session, commit, push to `origin main`, and run `/bootstrap`.
