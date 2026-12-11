---
name: maestro
description: Plan, track, resume, verify, park, wake, and archive work using repository-local Maestro sessions under `.agents/brain/sessions/`. Use for multi-step tasks, phased work, long-running tasks, project orchestration, explicit planning requests, work that must survive context changes across chats, archiving sessions, parking deferred or future work as a dormant session with wake conditions, and checking dormant sessions once active work is cleared.
---

# Maestro

A **session** (or **Maestro session**) is exclusively a repository-local work-record folder under `.agents/brain/sessions/`. A **chat** or **worker** is a conversation controlled by `coordinator/SKILL.md` and is never a session. Treat every user reference to a "session" as a Maestro session. Treat every user request to "archive" as moving one or more Maestro sessions to `.agents/brain/sessions/archive/`, never as archiving chats or workers.

Run scripts with the skill directory as the base path, for example `python3 <skill-dir>/scripts/sessions.py status`.

## 1. Orient

Before forming or resuming any Maestro session, acquaint yourself thoroughly with the repository, rules, and skills:

1. Identify the project root and discover all agent instruction and state directories (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.agents/`, `.claude/`, `.cursor/`, `.github/`, and any memory index, handoff folder, or sessions folder).
2. Read the host's global rules and every repository instruction and `.agents/rules/*.md` file in full.
3. Map the project: if `graphify-out/graph.json` or `graphify-out/GRAPH_REPORT.md` exists (or when `graphify` applies to the repository), activate `graphify/SKILL.md` and query `graph_stats`, `god_nodes`, and `GRAPH_REPORT.md`; where `graphify` does not apply, read the repository's documentation and configuration files in full.
4. Inspect the skill catalogue against the project map and task, identify every skill applicable to the project, and read each applicable `SKILL.md` (with its routed `references/` and `examples/`) in full from disk.
5. Read `.agents/MEMORY.md` in full when it exists, every topic file or `.agents/resources/` entry linked for the active scope, and relevant files in `.agents/brain/handoffs/`.
6. Read the repository's persistent approval mode with `python3 scripts/sessions.py approval` (`ask`, `true`, `false`); record any new user approval directive immediately with `python3 scripts/sessions.py approval set <ask|true|false> "<note>"`.
7. Run `python3 scripts/sessions.py status` to list every active and dormant Maestro session and the active `approval_mode`.
8. Close finished and stale Maestro sessions with `python3 scripts/sessions.py stale --apply`, and report the closures to the user in one line.
9. Match the current task to the remaining active Maestro sessions by objective and slug. Match it to a dormant Maestro session only when the user names that work or `approval_mode` is `true` and its conditions are met.
10. Do not create a duplicate Maestro session.
11. Activate `steward/SKILL.md` and size the plan to the capacity in `~/.agents/system-profile.md`.

Read [dormant sessions](references/session-lifecycle.md#dormant) before parking, checking, or waking a Maestro session.

Read [brain conventions](references/brain-conventions.md) before creating or moving session files.

## 2. Resume or create a session

### Resume

Read session and context files in this strict priority order:

1. `goal.md` (if in a child session, read the child `goal.md` then the parent `goal.md`).
2. `tasks.md`.
3. `implementation_plan.md`.
4. `walkthrough.md`.
5. `.agents/MEMORY.md` (index only; load only the specific linked `.agents/rulings/*.md`, `.agents/memory/*.md`, or `.agents/resources/*` files whose scope matches the active task).
6. Continue the current `[/]` task or the first `[ ]` task without re-planning completed work.
7. **Mandatory evidence reliance:** Parent and child agents must actively inspect, view, and rely on every embedded image, annotated expected-result illustration, code snippet, and excerpt in `goal.md`, `implementation_plan.md`, and `evidence/`; never ignore or skim them.

### Create

1. Create `.agents/brain/sessions/active/YYYY-MM-DD-HHMM-<slug>/` (or `children/YYYY-MM-DD-HHMM-<slug>/` inside a parent session for a delegated workstream).
2. Use local time and a two-to-five-word lowercase slug.
3. Create `meta/`, `evidence/`, `session.json` (when using parent/child sessions), `goal.md`, `implementation_plan.md`, `tasks.md`, and `walkthrough.md`.
4. Make `goal.md` mandatory for every non-trivial, parent, or child session; house the user's full will, explanation, and context as close to the user's request as possible while meeting grammatical and quality standards, together with problem definition, required skills, linked evidence, and falsifiable success criteria.
5. Put text sources and research notes in `meta/`. Put screenshots, page renders, and verification evidence for active and dormant sessions inside `<session>/evidence/` so they remain in Git and are never deleted.

## 3. Write the plan and maintain high-fidelity files

Write `goal.md` and `implementation_plan.md` before substantive edits. **Unconditional prohibition on summaries:** Never write `goal.md`, `implementation_plan.md`, `tasks.md`, or `walkthrough.md` as terse summaries or personal to-do lists. This prohibition is never balanced against conciseness, token-saving, or other instructions; on any conflict or inconsistency, the prohibition on summaries in Maestro sessions and chat prevails. Apply `AGENTS.md` §12.1 scaled minimum response depth in chat (`>= 150` words for single-part technical reports; `>= 600` words or `>= 100` words per part for complex/multi-part requests, comprehension checks, or multi-minute work; no floor for trivial greetings). Format session files cleanly with Markdown (reasonable paragraphs, bullets, numbered steps, blockquotes for verbatim quotes/emails, and code fences for code/commands only; never wrap emails or prose in code fences). Write every session as a self-contained document that any agent, including a weak model or one with zero prior context, can read and execute relying solely on that session (or child session).

1. **Illustrated comprehension and expected results:** When a request is complex, has moving parts, or asks for confirmation of comprehension, explain in detail in chat while including illustrations (such as annotated UI screenshots showing the expected result). Once the user approves (with or without corrections), store the approved annotated illustration in `<session>/evidence/` so executing and auditing agents can verify output against that exact standard. Inspect [illustrated reporting and batch execution](examples/illustrated-reporting-and-batch-execution.md) for annotated UI screenshot examples.
2. **Primary evidence by problem type and snippet threshold:** Thoroughly document the problem and embed primary evidence directly so future agents never have to hunt for it: UI issues with screenshots in `evidence/`, code issues with code snippets, document content issues with text excerpts, and document alignment or appearance issues with page screenshots in `evidence/`. Apply the **snippet threshold**: include snippets and annotated screenshots for UI, layout, frontend components, targeted code fixes, and key structural parts (such as heading titles of a long document) where visual/code specificity prevents the user from repeating themselves; do NOT paste full-body snippets when doing so would write the deliverable itself (e.g., a 10-page essay), providing detailed plans and structural outlines instead.
3. State the objective, final user-visible outcome, what the right results look like, and how to confirm them. For any document or prose deliverable, specify `Deliverable Tense and Modal Register` before drafting (legislative/prescriptive modals, prospective proposal tense, past-work tense, or legal state/judicial order).
4. List numbered, falsifiable acceptance criteria.
5. List proposed changes by component and file.
6. Mark each file `[NEW]`, `[MODIFY]`, `[MOVE]`, or `[DELETE]`.
7. List blocking questions.
8. List the verification method for every acceptance criterion.
9. Decide missing questions from repository memories, rulings, instructions, and docs/code first; stop for user input only when `approval_mode` is `false`, or when `approval_mode` is `ask` and a missing major or out-of-scope decision cannot be resolved from repository authority.
10. List each temporary artifact the work will create and the step that removes it.

## 4. Write and maintain tasks

1. Set the state at the top of `tasks.md`.
2. Divide work into ordered phases.
3. Use `[ ]` for not started.
4. Use `[/]` for the single active task.
5. Use `[x]` only after artifact verification.
6. Use `[!]` for a genuine blocker.
7. Add unplanned work under `## Added`.
8. Do not expand scope silently.
9. Update the task list immediately after each state change.

## 5. Execute

1. **Problem Specification & Settled-Child Gate (multi-child work):** Before executing a parent session with multiple children (e.g., 30 changes), confirm that every child's problem, "before" evidence, annotated "after" expected-result illustration, and intended approach are specified in Maestro (unless the change is minimal or actively being discussed/planned). As the user confirms alignment on each child, mark that child **settled and ready for implementation** in its `tasks.md` (`## State: PLANNING (settled)` or `session.json`). Once all children are settled, request permission before starting the implementation batch when `approval_mode` is `ask` or `false`.
2. **Mid-Execution Change Pause:** If the user requests a new change, update, or scope addition while execution is underway, pause execution immediately, plan and confirm that change (with before/after evidence) in a new Maestro child session, mark it settled upon user confirmation, and request permission to resume.
3. **Batch-Implement-Then-Batch-Verify (all deliverables):** Separate each session's `tasks.md` into `## Implementation` tasks and `## Audit and Verification` tasks (e.g., backend tests, DB tests, visual browser checks, document render checks). During execution, implement all settled children in parallel/batch without deviating to run per-child backend tests, DB tests, unrelated bug fixes, or per-child visual verification. Check off `[x]` implementation tasks only and skip audit/verification tasks during the implementation pass.
4. **Consolidated Verification & Targeted Fixes:** Once all children's implementation tasks are `[x]`, run the applicable verification/audit checks in batch across all deliverables (comparing against approved expected-result illustrations in `evidence/`), and apply targeted fixes only where gaps remain.
5. Preserve unrelated worktree changes and apply the skills triggered by each task.
6. Record material deviations, commands, and verification results in `walkthrough.md` after each completed phase.
7. Create a handoff before changing tasks or chats when reconstruction would otherwise be required.

## 6. Monitor thresholds

Read [goal protocol](references/goal-protocol.md) when `goal.md` exists.

1. Check progress, quality, and scope thresholds at the start of each continuation.
2. Decompose stalled work.
3. Re-plan work with repeated verification failures.
4. Handle scope additions by `approval_mode`: in `true` mode, record and execute bounded in-repository additions in `walkthrough.md`; in `ask` mode, stop for the user when added scope crosses the approved threshold; in `false` mode, obtain approval before any added work.
5. Record every threshold event in `walkthrough.md`.

## 7. Verify

Read [session lifecycle](references/session-lifecycle.md).

1. Confirm that every required task is `[x]`.
2. Verify each acceptance criterion against the exact final artifact.
3. Reopen failed criteria as tasks under `## Added`.
4. Run every required automated, manual, and visual check.
5. Read each changed instruction or narrative file in full.
6. Record evidence and limitations in `walkthrough.md`.
7. Run `steward/scripts/steward.py check` and resolve every finding.
8. Set the session state to `DONE` only after all criteria pass.

## 8. Preserve durable knowledge

Read [memory conventions](references/memory-conventions.md).

1. Identify user rulings, durable facts, and long-lasting reference assets that future work cannot recover cheaply from current artifacts.
2. Route user rulings to `.agents/rulings/R-NNN-<slug>.md`: when a ruling changes, rewrite the active ruling file in place with the new authoritative ruling and append one concise summarized row to its `## Change Log` table (delete completely retired ruling files) so agents never waste tokens reading superseded files.
3. Route durable non-policy project facts to `.agents/memory/<topic>.md`, updating an existing topic before creating a new one.
4. Route long-lasting reference documents, archives, specifications, and static non-session assets to `.agents/resources/` without duplicating their contents in `.agents/memory/` or `MEMORY.md`.
5. Keep `.agents/MEMORY.md` as a compact routing index (<= 150 lines) with `## Active Rulings`, `## Project Memory`, and an optional `## Project Resources` table when `.agents/resources/` is used.
6. Keep universal rules in `AGENTS.md`, static repository guardrails in `.agents/rules/`, task procedures in skills, and Maestro sessions, handoffs, approvals, and worker state in `.agents/brain/`.
7. Keep secrets, private strategy, and client-confidential content out of memory, rulings, and resources.

## 9. Close and archive

Read [session lifecycle](references/session-lifecycle.md#close).

1. Close a Maestro session as soon as one closed state applies, even when work remains:
   - `DONE`: every acceptance criterion passed.
   - `PARTIAL`: the user accepted the result or moved to other work; record the deferred items in `walkthrough.md`.
   - `SUPERSEDED`: another Maestro session took over; name it in `walkthrough.md`.
   - `ABANDONED`: no change for 14 days, no open user request, and no deferral by the user; park deferred work under Section 10 instead.
2. Fold the Maestro session's handoffs into `walkthrough.md`, then delete them.
3. Run `python3 scripts/sessions.py close <session> <STATE> "<note>"` to set the state, archive the folder (including nested `children/`) to `sessions/archive/`, and update `sessions/archive/INDEX.md`. A parent session cannot be closed as `DONE` while any nested child session remains open.
4. Apply user "archive" requests exclusively to Maestro sessions under `.agents/brain/sessions/`; route worker and chat cleanup (stop, close, delete) to `coordinator/SKILL.md`.
5. Do not edit an archived Maestro session; reopen one by moving it back to `sessions/active/`.
6. Run `python3 scripts/sessions.py prune --apply` to compress archived sessions older than 14 days by summarizing them in prose (not zipping) into `sessions/archive/summary/` (at most 3 summary folders) with all screenshots removed.
7. Report each closure to the user in one line.

## 10. Park and wake dormant sessions

1. Park a Maestro session as `DORMANT` instead of closing it when the user defers its work to the future or ties it to a condition: `python3 scripts/sessions.py dormant <session> "<reason>" --wake "<condition>"`. Repeat `--wake` for each condition. To park an archived Maestro session the user names, move it back to `sessions/active/` first.
2. Write each wake condition in a checkable form when possible: `date: YYYY-MM-DD`, `after: <session> closes`, or `exists: <project path>`. Write any other condition in plain words.
3. Never close, abandon, prune, or edit the plan of a dormant Maestro session.
4. Work every open active Maestro session first.
5. When no active Maestro session remains open, run `python3 scripts/sessions.py wake-check`.
6. For each session reported `ready` or `judge conditions`, decide each plain-word condition from current evidence, and apply `approval_mode`:
   - In `true` mode, automatically run `python3 scripts/sessions.py wake <session> "auto-wake under approval_mode=true"` for sessions whose conditions are met or that have none, and resume under Section 2.
   - In `ask` or `false` mode, ask the user for permission before running `python3 scripts/sessions.py wake <session> "<user approval>"`, naming the session, its reason, and each condition with its result.
7. Leave a session dormant when its conditions are not met or the user declines, and report it in one line.

Inspect [session examples](examples/session-lifecycle-and-recovery.md) for task state transitions and recovery patterns.

## 11. Pre-completion checklist

Before marking a Maestro session complete, confirm evidence exists for each item:

- [ ] Global rules, repository instructions, project map (`graphify` or docs/configs), applicable skills, memories, and `approval_mode` read before forming or resuming the session.
- [ ] Every listed task in `tasks.md` is marked `[x]`.
- [ ] Every acceptance criterion in `implementation_plan.md` verified against the exact final artifact.
- [ ] Any failed check or unexpected defect reopened under `## Added` and resolved.
- [ ] `walkthrough.md` records verifiable evidence, test commands, and limitations.
- [ ] All changed narrative or instruction files read manually in full from start to finish.
- [ ] Durable knowledge and decisions recorded in `.agents/MEMORY.md` or topic files.
- [ ] Steward check clean and every temporary artifact removed.
- [ ] Maestro session closed with `DONE`, `PARTIAL`, `SUPERSEDED`, or `ABANDONED` and archived, parked as `DORMANT` with its reason and wake conditions, or left active in an open state.
- [ ] Dormant Maestro sessions checked with `wake-check` once no active Maestro session remained open, and woken only under `approval_mode=true` (when conditions pass) or explicit user approval.
- [ ] Terminology kept distinct: "session" and "archive" applied exclusively to Maestro sessions, never to chats or workers.
- [ ] Zero AI attribution across all session artifacts and commits.
- [ ] No U+2014 em dashes in normal prose.

