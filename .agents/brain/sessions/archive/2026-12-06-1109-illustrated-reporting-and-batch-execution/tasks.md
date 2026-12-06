# Tasks: Illustrated Reporting, Unconditional No-Summary Rule, Evidence Reliance, and Batch Execution
## State: DONE (Implemented illustrated reporting, unconditional no-summary rule, evidence reliance, and batch execution)
## Implementation
- [x] Create Maestro session and copy annotated screenshot examples into `evidence/` and `maestro/examples/assets/`
- [x] Update `AGENTS.md` (no-summary precedence, illustrated reporting + threshold, evidence reliance, batch execution) while keeping `< 2,500` words
- [x] Update `maestro/SKILL.md`, `maestro/references/goal-protocol.md`, `maestro/references/session-lifecycle.md`, and create `maestro/examples/illustrated-reporting-and-batch-execution.md`
- [x] Update `coordinator/SKILL.md` for batch-implement-then-batch-verify and evidence reliance

## Audit and Verification
- [x] Verify `wc -w AGENTS.md` is strictly `< 2,500` words (`2,486` words)
- [x] Run `./tools/validate-all.sh` and confirm all skills pass
- [x] Run `steward.py check` and `graphify update .` and confirm clean state
