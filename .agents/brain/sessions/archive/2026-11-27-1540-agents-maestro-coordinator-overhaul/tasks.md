# Tasks: AGENTS.md, Coordinator, Maestro, Steward, and .agents Overhaul
## State: DONE (Harmonized .agents storage and rulings/memory, added Maestro parent/child sessions and mandatory goal.md, and updated Coordinator to tool-adaptive 60m/30m heartbeat with browser usage fallback)
## Phase 1: Session Setup and AGENTS.md
- [x] Create durable Maestro session `2026-11-27-1540-agents-maestro-coordinator-overhaul`
- [x] Update `AGENTS.md` Sections 10.1 and 13.2 within 2,500-word cap

## Phase 2: Coordinator Overhaul
- [x] Update `coordinator/SKILL.md`
- [x] Update `coordinator/references/heartbeat-and-wake.md` and `references/delegation.md`
- [x] Update `coordinator/assets/heartbeat-prompts.md`, `examples/coordination.md`, and `evals/evals.json`

## Phase 3: Maestro and Steward Overhaul
- [x] Update `maestro/SKILL.md` and references (`brain-conventions.md`, `session-lifecycle.md`, `goal-protocol.md`, `memory-conventions.md`)
- [x] Update `maestro/scripts/sessions.py` for nested `children/` and parent-close guard
- [x] Update `steward/SKILL.md`, `references/decision-rules.md`, and `scripts/steward.py`

## Phase 4: Harmonize Repo .agents, Verify, Commit, Push, and Bootstrap
- [x] Migrate repo rulings to `.agents/rulings/` and rewrite `.agents/MEMORY.md`
- [/] Run verification checks, `graphify update .`, and close/archive this Maestro session
- [ ] Commit, push to `origin main`, and run `/bootstrap` across installed hosts
