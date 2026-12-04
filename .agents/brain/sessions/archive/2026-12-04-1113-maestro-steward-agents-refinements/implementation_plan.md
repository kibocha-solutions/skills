# Implementation Plan: Refine Global AGENTS.md, Maestro Session Standards, and Steward Evidence Rules

## 1. Objective and Final Outcome

Update `AGENTS.md`, the `maestro` skill (instructions, references, and `scripts/sessions.py`), and the `steward` skill (instructions, references, and `scripts/steward.py`) so that:

1. Every agent immediately understands the user's exact terminology (`worker`/`chat`/`agent` = external thread, `session` = Maestro session, `sub-agent` = internal subagent only when expressly stated).
2. Maestro sessions are written as comprehensive, self-contained, zero-context execution documents starting from `goal.md` and embedding primary evidence (screenshots, code snippets, text excerpts, or page renders), full plans, expected outcomes, verification methods, and checkable tasks.
3. Active and dormant Maestro session screenshots live inside the session folder itself (carried in Git) and are protected from deletion or relocation by `steward`.
4. Archived Maestro sessions older than 14 days are summarized (compressed into prose, not zipped) into a single summary session/record with all screenshots removed.

## 2. Current State Evidence

1. **`AGENTS.md` word budget (`R-001`):**
   - `wc -w /mnt/data/workspace/skills/AGENTS.md` reports `2498` words (limit is `< 2500` words per `.agents/rulings/R-001-agents-md-limits.md` and `tools/validate-all.sh`).
   - Adding the 3-item terminology list at the top of `AGENTS.md` (~110-140 words) requires tightening ~120-150 words of redundant prose elsewhere in `AGENTS.md` while preserving §§3-11 numbering and all binding rules.

2. **`maestro/SKILL.md` and `maestro/references/goal-protocol.md`:**
   - Currently, `maestro/SKILL.md` line 51 states: `Put screenshots, renders, logs, and other evidence in ~/.agents/evidence/<project>/<session>/ (steward.py store path evidence).`
   - `maestro/references/goal-protocol.md` lines 21-22 reference `<~/.agents/evidence/<project>/<session>/<file>>`.
   - `maestro/references/brain-conventions.md` line 53 instructs keeping screenshots and renders in `~/.agents/evidence/`.

3. **`maestro/scripts/sessions.py` (lines 187-218, 326-365):**
   - `move_evidence(folder)` moves all `EVIDENCE_EXT` files out of `folder` into `~/.agents/evidence/<project>/<folder.name>/` during `archive_session()`.
   - `prune(args)` currently retires tracked archive folders with `git rm` (leaving a `git checkout` line in `INDEX.md`) or bundles untracked ones into `YYYY-Qn.tar.gz` instead of summarizing archived sessions older than 14 days into a single summary session without screenshots.

4. **`steward/SKILL.md` and `steward/scripts/steward.py` (lines 452-458, 517-521):**
   - `steward/SKILL.md` §6.1 forbids saving screenshots/renders in `.agents/`.
   - `steward.py` `auto_clean()` (lines 452-458) moves untracked `.agents/` files matching `EVIDENCE_EXT` to `~/.agents/evidence/<project>/steward-auto/`.
   - `steward.py` `findings()` (lines 517-521) flags untracked `.agents/` files matching `EVIDENCE_EXT` as violations.
   - Neither exempts `.agents/brain/sessions/active/<session>/` or `.agents/brain/sessions/dormant/<session>/`.

## 3. Proposed Changes by Component and File

1. **`AGENTS.md` `[MODIFY]`**
   - Add the numbered terminology override list in the first lines under `# Universal Agent Rules` (before Section 1), defining `worker`/`chat`/`agent`, `session`, and `sub-agent` per the user's specification.
   - Tighten redundant phrasing in later sections (without altering §§3-11 numbering or weakening any rule) so total word count stays strictly `< 2,500` words.

2. **`maestro/SKILL.md` `[MODIFY]`**
   - Update §2 (Create), §3 (Write the plan and maintain high-fidelity files), and §9 (Close and archive) to:
     - Require `goal.md` to capture the user's full will, explanation, and context with minimal drift while meeting grammar/quality standards.
     - Require comprehensive, zero-context session files (`goal.md`, `implementation_plan.md`, `tasks.md`, `walkthrough.md`) with embedded primary evidence (UI screenshots, code snippets, document excerpts, or page screenshots), full solution plan, expected results, verification steps, and checkable tasks.
     - Store active and dormant session screenshots/evidence inside the session folder itself (e.g., `<session>/evidence/` or `<session>/screenshots/`) so Git tracks them.
     - Specify 14-day archived-session compression: summarize archived sessions older than 14 days into a single summary session/document with no screenshots (not a zip/tar archive).

3. **`maestro/references/goal-protocol.md`, `maestro/references/brain-conventions.md`, `maestro/references/session-lifecycle.md` `[MODIFY]`**
   - Align `goal.md` template and instructions with the zero-context, full-will standard and per-problem-type evidence requirements (UI screenshot, code snippet, doc excerpt, page screenshot).
   - Update session directory layout to include `evidence/` inside `<session>/` for active and dormant sessions.
   - Update Archive and Retention rules to document the 14-day retention period and prose summarization into a single summary session with screenshots removed.

4. **`maestro/scripts/sessions.py` `[MODIFY]`**
   - Stop moving screenshots/evidence out of active/dormant sessions into `~/.agents/evidence/` while active or dormant.
   - Implement 14-day archive compression (`prune` or `compress-archive` command): for archived sessions older than 14 days, generate/append a single consolidated summary session (no screenshots, prose summary preserving outcome, key decisions, and changed scope) and remove the old archived folders and their screenshots.

5. **`steward/SKILL.md`, `steward/references/decision-rules.md`, `steward/scripts/steward.py` `[MODIFY]`**
   - Explicitly exempt screenshots and evidence stored inside active and dormant Maestro sessions (`.agents/brain/sessions/active/` and `.agents/brain/sessions/dormant/`) from deletion, relocation, and `steward.py check` / `stop` findings.
   - Clarify that non-session evidence or stray `.agents/` binaries outside active/dormant Maestro sessions still go to `~/.agents/evidence/`.

## 4. Blocking Questions / Decisions to Confirm

1. **Archive compression target format:** When archived sessions older than 14 days are compressed (summarized, not zipped) into a single summary session with no screenshots, should they be consolidated into a single summary session folder under `sessions/archive/` (e.g., `sessions/archive/summary-YYYY-MM/` or `sessions/archive/compressed-summary/` with `walkthrough.md` / `summary.md` and `INDEX.md` updated) and the individual >14-day folders removed from disk?
2. **`AGENTS.md` word limit (`R-001`):** `AGENTS.md` is currently 2,498 words (limit `< 2,500`). Confirm whether to tighten ~130 words of existing prose in `AGENTS.md` to stay under 2,500 words, or raise the `R-001` / `validate-all.sh` word cap.

## 5. Verification Plan

- **SC-1:** Run `wc -w AGENTS.md` (must be `< 2500`) and `./tools/validate-all.sh` (must exit 0 with zero errors).
- **SC-2 & SC-3:** Read all modified `.md` files in full; run `python3 steward/scripts/steward.py check` with a test screenshot inside an active Maestro session folder (`.agents/brain/sessions/active/<session>/evidence/test.png`) and confirm `steward.py check` reports zero findings and does not delete or move it.
- **SC-4:** Smoke-test `maestro/scripts/sessions.py status`, `stale`, and archive compression on a temporary test fixture (cleaned up afterward) to verify 14-day summarization removes screenshots and produces a single prose summary session without zipping.
- **SC-5:** Run `graphify update .` and `steward.py check` to confirm clean repository state.

## 6. Temporary Artifacts

- Any temporary test directory created under `~/.agents/scratch/` for testing `sessions.py` 14-day compression will be deleted immediately after verification.
