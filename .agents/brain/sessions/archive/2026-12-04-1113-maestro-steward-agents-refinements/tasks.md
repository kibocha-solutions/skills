# Tasks: Refine Global AGENTS.md, Maestro Session Standards, and Steward Evidence Rules
## State: DONE (All refinements applied, validated, and smoke-tested)
## Phase 1: Orient and Create Session
- [x] Read `maestro/SKILL.md`, `steward/SKILL.md`, `graphify/SKILL.md`, `.agents/MEMORY.md`, and `.agents/rulings/R-001-agents-md-limits.md` in full
- [x] Inspect `AGENTS.md` word count and `sessions.py` / `steward.py` evidence and archive logic
- [x] Create Maestro session `2026-12-04-1113-maestro-steward-agents-refinements` with comprehensive `goal.md`, `implementation_plan.md`, `tasks.md`, and `walkthrough.md`
- [x] Confirm comprehension with the user and resolve open design questions before editing

## Phase 2: Update Global AGENTS.md
- [x] Add the 3-item terminology override list (`worker`/`chat`/`agent`, `session`, `sub-agent`) to the first lines of `AGENTS.md`
- [x] Tighten redundant prose in `AGENTS.md` so word count remains `< 2,500` words and §§3-11 numbering stays intact (`2,451` words)

## Phase 3: Update Maestro Skill and Scripts
- [x] Update `maestro/SKILL.md` for full-will `goal.md`, zero-context comprehensive session files, embedded evidence by problem type, in-session screenshot storage, and 14-day prose compression of archived sessions
- [x] Update `maestro/references/goal-protocol.md`, `maestro/references/brain-conventions.md`, and `maestro/references/session-lifecycle.md` to match
- [x] Update `maestro/scripts/sessions.py` to keep screenshots in active/dormant sessions and implement 14-day archive summarization without screenshots

## Phase 4: Update Steward Skill and Scripts
- [x] Update `steward/SKILL.md` and `steward/references/decision-rules.md` to explicitly protect screenshots/evidence inside active and dormant Maestro sessions
- [x] Update `steward/scripts/steward.py` (`auto_clean()` and `findings()`) to exempt active and dormant Maestro session evidence from relocation, deletion, or findings

## Phase 5: Verify and Synchronize
- [x] Run `./tools/validate-all.sh` and `wc -w AGENTS.md`
- [x] Test `steward.py check` with in-session screenshot evidence and smoke-test `sessions.py` 14-day archive compression
- [x] Read all modified markdown files in full, run `graphify update .`, and run `steward.py check`
