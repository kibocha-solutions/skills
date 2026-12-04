# Walkthrough: Refine Global AGENTS.md, Maestro Session Standards, and Steward Evidence Rules

Updated `AGENTS.md`, `maestro` (`SKILL.md`, `goal-protocol.md`, `brain-conventions.md`, `session-lifecycle.md`, `sessions.py`), and `steward` (`SKILL.md`, `decision-rules.md`, `steward.py`) to enforce user terminology, zero-context comprehensive Maestro sessions, in-session Git-tracked screenshots, and 14-day archive prose compression into `archive/summary/` (max 3 summary folders).

## Chronological Log

### 2026-12-04 11:13 — Orient and Session Creation
- Queried `graphify` (`graph_stats`, `god_nodes`, `query_graph`) for `/mnt/data/workspace/skills` (1,002 nodes, 2,438 edges, 69 communities, matching HEAD `1f93c041797046340baa3ade09d62173daebe8eb`).
- Read `maestro/SKILL.md`, `steward/SKILL.md`, `graphify/SKILL.md`, `.agents/MEMORY.md`, `.agents/rulings/R-001-agents-md-limits.md`, `.agents/memory/skills-repo-deployment-workflow.md`, `maestro/references/brain-conventions.md`, `maestro/references/session-lifecycle.md`, `maestro/references/goal-protocol.md`, and `steward/references/decision-rules.md`.
- Checked `AGENTS.md` word count (`2,498` words vs `< 2,500` limit in `R-001`) and inspected `maestro/scripts/sessions.py` and `steward/scripts/steward.py`.
- Created session `.agents/brain/sessions/active/2026-12-04-1113-maestro-steward-agents-refinements/` in `PLANNING` state and confirmed comprehension with the user.

### 2026-12-04 11:30 — Implementation and Verification
- Added the 3-item terminology override list to the top of `AGENTS.md` and tightened prose to `2,451` words (`< 2,500` per `R-001`) while preserving §§3-11 numbering.
- Updated `maestro/SKILL.md`, `maestro/references/goal-protocol.md`, `maestro/references/brain-conventions.md`, `maestro/references/session-lifecycle.md`, and `maestro/scripts/sessions.py` for full-will `goal.md`, zero-context comprehensive session files with embedded primary evidence, in-session `<session>/evidence/` storage, and 14-day prose summarization into `sessions/archive/summary/` (capped at 3 summary folders, screenshots removed).
- Updated `steward/SKILL.md`, `steward/references/decision-rules.md`, and `steward/scripts/steward.py` to exempt active and dormant Maestro session evidence from relocation, deletion, or findings.
- Verified with `./tools/validate-all.sh` (all 26 skills passed), `steward.py check` (clean), an isolated scratch smoke test for `steward.py check` and `sessions.py prune --apply` (passed and scratch deleted), and `graphify update .` (1,011 nodes, 2,452 edges, 69 communities).
