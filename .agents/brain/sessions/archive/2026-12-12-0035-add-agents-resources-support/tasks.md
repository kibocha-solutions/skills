# Tasks: Support `.agents/resources/` Across `steward` and `maestro`
## State: DONE (Added backward-compatible .agents/resources/ support across steward and maestro, verified all checks, updated graphify, and ran bootstrap.)
## Implementation
- [x] Create Maestro session and stage pre-revision skill snapshots in scratch store.
- [x] Update `steward/scripts/steward.py` for `resources/` allowance and static-vs-transient asset handling.
- [x] Update `steward/SKILL.md` and `steward/references/decision-rules.md`.
- [x] Update `maestro/SKILL.md`, `maestro/references/brain-conventions.md`, and `maestro/references/memory-conventions.md`.

## Audit and Verification
- [x] Re-read all modified Markdown files in full and check `skill-authoring-standard.md` compliance.
- [x] Run `bash tools/validate-all.sh`.
- [x] Run `steward.py check`, `sessions.py status`, and targeted `.agents/resources/` check test in a temporary repo.
- [x] Clean up scratch snapshot and temporary test directory.
- [x] Run `graphify update .` and `bootstrap` alignment.
