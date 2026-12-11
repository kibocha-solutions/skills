# Implementation Plan: Support `.agents/resources/` Across `steward` and `maestro`

## Objective
Add first-class, backward-compatible support for `<project-root>/.agents/resources/` across `steward` and `maestro` documentation, conventions, and validation scripts.

## Proposed Changes

### 1. Steward Skill and Script
- [MODIFY] `steward/scripts/steward.py`
  - Add `"resources"` to `ALLOWED_DOT_AGENTS`.
  - Add `TRANSIENT_LOG_EXT = re.compile(r"\.(har|trace|log)$", re.I)`.
  - Update `_is_protected_session_evidence` (or add `_is_allowed_dot_agents_asset(rel: str)`) so that `.agents/brain/sessions/{active,dormant,archive}/` remains protected for all session evidence, and `.agents/resources/` is protected for static reference files and assets while still flagging/cleaning transient `.log`, `.har`, and `.trace` files placed inside `.agents/resources/`.
- [MODIFY] `steward/SKILL.md`
  - Update Section 6 (`Place working files outside the project and govern .agents/`) to include `resources/` in the allowed layout, distinguish long-lasting static reference files/archives in `.agents/resources/` from transient non-session evidence/logs in `~/.agents/evidence/`, and note backward compatibility.
- [MODIFY] `steward/references/decision-rules.md`
  - Update `## Repository .agents/ hygiene` to include `resources` in the allowed top-level entries, add a role-separation table for `.agents/`, clarify static-vs-transient treatment in `.agents/resources/`, and note backward compatibility.

### 2. Maestro Skill and References
- [MODIFY] `maestro/SKILL.md`
  - Update Section 8 (`Preserve durable knowledge`) and Section 2 (`Resume`) to reflect optional `.agents/resources/` indexing in `MEMORY.md` without duplicating resource contents.
- [MODIFY] `maestro/references/brain-conventions.md`
  - Add `resources/` to `## Directory layout` with role-separation notes and backward-compatibility note, and document `.agents/resources/` under `## Version control`.
- [MODIFY] `maestro/references/memory-conventions.md`
  - Update `## Placement` to define the role separation across `MEMORY.md`, `rulings/`, `memory/`, `resources/`, `rules/`, and `brain/`.
  - Update `## Unified memory index (MEMORY.md)` to document an optional `## Project Resources` table (`| Resource | When to Read | Format / Scope | File |`) for indexing `.agents/resources/` without duplicating contents, preserving backward compatibility with two-table `MEMORY.md` files.

### 3. Verification and Post-Edit Alignment
- Run `bash tools/validate-all.sh`.
- Run `python3 steward/scripts/steward.py check` and `python3 maestro/scripts/sessions.py status` (plus `approval`, `wake-check`, `index` dry check).
- Run a temporary-directory test verifying `steward.py check` behavior on `.agents/resources/` with static `.pdf`/`.png`/`.zip` files vs transient `.log`/`.har`/`.trace` files vs legacy `.agents/` without `resources/`.
- Delete the temporary test directory and `~/.agents/scratch/add-agents-resources/` snapshot after verification.
- Run `graphify update .` to keep `graphify-out/` synchronized.
- Handle `bootstrap` alignment per `bootstrap/SKILL.md` and repository deployment workflow.

## Temporary Artifacts
- `~/.agents/scratch/add-agents-resources/skill-snapshot/` (deleted in cleanup step).
- Temporary git test repo under `~/.agents/scratch/test-resources-check/` (deleted immediately after test).
