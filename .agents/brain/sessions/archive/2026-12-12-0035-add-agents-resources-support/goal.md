# Goal: Support `.agents/resources/` Across `steward` and `maestro`

## 1. User Intent and Verbatim Instructions
Update the `steward` and `maestro` skills (including their references and validation scripts) to support a dedicated `.agents/resources/` directory as part of the standard `<project-root>/.agents/` layout for long-lasting project documents, reference corpora, archives, and non-session assets.

Specifically:
1. Define the role separation across `.agents/` so that:
   - `.agents/rules/` holds static repository guardrails;
   - `.agents/rulings/` holds authoritative user rulings;
   - `.agents/memory/` holds compact, atomic durable project facts;
   - `.agents/resources/` holds long-lasting reference documents, archives, specifications, and static assets that outlive individual Maestro sessions; and
   - `.agents/brain/` holds Maestro sessions, handoffs, approvals, and worker state.
2. Update `steward` documentation and `steward.py check`:
   - Add `resources/` to the allowed top-level entries inside `<repo>/.agents/` so `steward.py check` does not flag it as an untracked non-standard directory.
   - Clarify how `steward.py check` treats long-lasting static reference files or assets inside `.agents/resources/` versus transient non-session evidence or logs.
3. Update `maestro` conventions and `MEMORY.md` routing:
   - Document `.agents/resources/` in the directory layout and memory/routing conventions so `.agents/MEMORY.md` can index or link to long-lasting resources cleanly without duplicating their contents.
4. Verify:
   - Run the relevant skill and script checks to confirm `steward.py` and `sessions.py` execute cleanly after the update.
5. Use `/skill-creator` authoring standards, ensure the design is backward compatible (accepting the previous `.agents/` design without triggering a restructure unless expressly requested), and run `bootstrap` after completion.

## 2. Problem Definition and Primary Evidence
Currently:
- `steward/scripts/steward.py` defines `ALLOWED_DOT_AGENTS = {"MEMORY.md", "rulings", "memory", "rules", "brain"}` (line 47). Any untracked `.agents/resources/` directory is flagged by `findings()` (line 554) as `untracked non-standard .agents/ entries: resources`.
- `steward/scripts/steward.py` flags any untracked file under `.agents/` matching `EVIDENCE_EXT` (`png`, `jpg`, `pdf`, `zip`, `tar`, `gz`, `log`, `har`, `trace`, etc.) unless `_is_protected_session_evidence(rel)` returns `True` (lines 426-432, 461, 526-530). Without exemption for `.agents/resources/`, static reference PDFs, diagrams, or archives placed in `.agents/resources/` would be flagged by `steward.py check` and moved to `~/.agents/evidence/` by `check --fix` or `stop` in `true` mode.
- `steward/SKILL.md` (line 73) and `steward/references/decision-rules.md` (line 77) list only `MEMORY.md`, `rulings`, `memory`, `rules`, and `brain`.
- `maestro/references/brain-conventions.md` (lines 6-19) and `maestro/references/memory-conventions.md` (lines 6-14, 71-78) do not include `.agents/resources/` in the directory layout or `MEMORY.md` routing conventions.

## 3. Non-Negotiable Constraints, Tense/Register, and Required Skills
- Required skills: `skill-creator`, `steward`, `maestro`, `graphify`, `bootstrap`.
- Repository `approval_mode`: `ask` (default).
- Deliverable register: Skill documentation uses imperative sentences in execution order per `skill-creator/references/skill-authoring-standard.md`, with no U+2014 em dashes and zero AI attribution.
- Backward compatibility: Existing `.agents/` layouts without `.agents/resources/` and existing two-table `.agents/MEMORY.md` files (`## Active Rulings`, `## Project Memory`) must remain valid without requiring restructuring.

## 4. Reference Assets and Evidence
- Pre-revision skill snapshots staged in `~/.agents/scratch/add-agents-resources/skill-snapshot/`.

## 5. Expected Results and Falsifiable Success Criteria
- [ ] SC-1: `steward/scripts/steward.py` includes `"resources"` in `ALLOWED_DOT_AGENTS` and exempts static reference files/assets in `.agents/resources/` from the non-session evidence finding while still flagging transient `.log`, `.har`, and `.trace` files inside `.agents/resources/` and non-session evidence elsewhere in `.agents/`. | Verification: `python3 steward/scripts/steward.py check` and targeted temporary-repo test.
- [ ] SC-2: `steward/SKILL.md` and `steward/references/decision-rules.md` document `.agents/resources/`, role separation, static-vs-transient evidence rules, and backward compatibility. | Verification: Full file read and `bash tools/validate-all.sh`.
- [ ] SC-3: `maestro/SKILL.md`, `maestro/references/brain-conventions.md`, and `maestro/references/memory-conventions.md` document `.agents/resources/`, role separation across all five `.agents/` directories, `MEMORY.md` resource routing without content duplication, and backward compatibility. | Verification: Full file read and `bash tools/validate-all.sh`.
- [ ] SC-4: `steward.py` and `sessions.py` execute cleanly, `tools/validate-all.sh` passes, and `graphify update .` + `bootstrap` alignment succeed. | Verification: Command exit codes `0` recorded in `walkthrough.md`.

## 6. Thresholds
```yaml
thresholds:
  progress:
    stall_turns: 4
  quality:
    max_retries: 2
  scope:
    max_added_tasks_pct: 30
```
