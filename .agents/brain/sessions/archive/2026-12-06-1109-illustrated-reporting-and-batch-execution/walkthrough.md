# Walkthrough: Illustrated Reporting, Unconditional No-Summary Rule, Evidence Reliance, and Batch Execution

Updated `AGENTS.md`, `maestro` (`SKILL.md`, `goal-protocol.md`, `session-lifecycle.md`, `examples/illustrated-reporting-and-batch-execution.md`, and `examples/assets/`), and `coordinator/SKILL.md` to enforce unconditional no-summary precedence, illustrated comprehension/reporting with annotated UI screenshot examples and snippet thresholds, mandatory reliance on session evidence, and batch-implement-then-batch-verify across all deliverables.

## Chronological Log

- Created Maestro session `2026-12-06-1109-illustrated-reporting-and-batch-execution` and saved both annotated screenshot examples in `evidence/` and `maestro/examples/assets/`.
- Updated `AGENTS.md` (§4.2, §12.1, §12.2) while keeping word count at `2,486` words (`< 2,500` per `R-001`).
- Updated `maestro/SKILL.md`, `maestro/references/goal-protocol.md`, `maestro/references/session-lifecycle.md`, and created `maestro/examples/illustrated-reporting-and-batch-execution.md`.
- Updated `coordinator/SKILL.md` (§3.1, §3.2, §3.8) for Problem Specification Gate, batch implementation without mid-batch testing loops, consolidated verification, and mandatory evidence reliance.
- Verified with `./tools/validate-all.sh`, `steward.py check`, and `graphify update .`.
