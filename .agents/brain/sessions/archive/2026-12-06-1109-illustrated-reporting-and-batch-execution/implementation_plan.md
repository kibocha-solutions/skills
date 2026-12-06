# Implementation Plan: Illustrated Reporting, Unconditional No-Summary Rule, Evidence Reliance, and Batch Execution

## 1. Objective

Update `AGENTS.md`, `maestro` (instructions, references, and a new illustrated example with assets), and `coordinator/SKILL.md` to enforce:
1. Unconditional prohibition on summaries in Maestro sessions and chat (never balanced against other instructions; prevails on conflict).
2. Illustrated explanations and expected-result annotated screenshots for complex/multi-part requests or comprehension checks, saved to `<session>/evidence/` upon approval.
3. Mandatory reliance on session evidence (images, annotated screenshots, snippets, excerpts) by parent and child sessions.
4. Explicit snippet/illustration threshold (UI/code/key-headings vs. full-body deliverables like a 10-page essay).
5. Batch-implement-then-batch-verify across all deliverables (Problem Specification Gate -> Parallel Batch Implementation checking off implementation tasks only -> Consolidated Audit/Verification Pass + targeted fixes).

## 2. Proposed Changes

- **`AGENTS.md` `[MODIFY]`**: Strengthen §4.2, §12.1-12.2, and §13.3 while tightening ~60 words of redundant phrasing so total word count remains `< 2,500` words.
- **`maestro/SKILL.md` `[MODIFY]`**: Update §§2, 3, 4, 5, and 7 for unconditional no-summary precedence, expected-result illustrations in `evidence/`, mandatory evidence reliance, snippet threshold, and batch-implement-then-batch-verify.
- **`maestro/references/goal-protocol.md` `[MODIFY]`**: Add expected-result illustration section and snippet threshold guidance.
- **`maestro/references/session-lifecycle.md` `[MODIFY]`**: Separate Implementation vs. Audit/Verification tasks in `EXECUTING` and `VERIFYING` for batch execution across all deliverables.
- **`maestro/examples/illustrated-reporting-and-batch-execution.md` `[NEW]`** + **`maestro/examples/assets/annotated-table-example.jpg` `[NEW]`** + **`maestro/examples/assets/annotated-form-example.jpg` `[NEW]`**: Provide concrete annotated UI reporting examples and a 30-child batch execution example.
- **`coordinator/SKILL.md` `[MODIFY]`**: Update §§3, 4, and 5 to enforce Problem Specification Gate, batch implementation pass (no mid-batch test loops), consolidated verification, and evidence reliance.

## 3. Verification Plan

- Run `wc -w AGENTS.md` (`< 2500`).
- Run `./tools/validate-all.sh` (all skills must pass).
- Run `python3 steward/scripts/steward.py check` (must be clean).
- Run `graphify update .` and read modified files in full.
