# Session Lifecycle

## States

Use these states in `tasks.md`:

| State | Required action |
|---|---|
| `INIT` | Create the session files. |
| `PLANNING` | Write the plan and initial tasks. |
| `EXECUTING` | Complete tasks in order. |
| `VERIFYING` | Test every acceptance criterion. |
| `BLOCKED` | Record the blocker and required input. |
| `DONE` | Closed: every acceptance criterion passed. |
| `PARTIAL` | Closed: the user accepted the result or moved on; deferred items recorded. |
| `SUPERSEDED` | Closed: another Maestro session took over. |
| `ABANDONED` | Closed: no change for 14 days and no open user request. |
| `DORMANT` | Parked: future or condition-bound work kept under `sessions/dormant/`, exempt from closing, staleness, and pruning. |

Write the state as the first state line of `tasks.md`, exactly `## State: <STATE>` with an optional parenthesized note. Never use another word or format.

## INIT

1. Create the session directory.
2. Create required files.
3. Add available task context to `meta/`.
4. Set the state to `PLANNING`.

## PLANNING

1. Write the objective.
2. Write falsifiable acceptance criteria.
3. List proposed file changes.
4. Write the verification plan.
5. Write ordered tasks.
6. Resolve blocking questions.
7. Set the state to `EXECUTING`.

## EXECUTING

1. **Problem Specification & Settled-Child Gate:** For multi-child work, confirm every child's problem, "before" evidence, and annotated "after" illustration are specified and marked settled upon user confirmation before starting implementation (unless minimal or still in discussion). Under `ask` or `false` mode, request permission once all children are settled.
2. **Mid-Execution Change Pause:** If the user requests a new change or update mid-execution, pause immediately, plan and confirm it in a new Maestro child session, and request permission to resume.
3. **Batch Implementation Pass:** Separate `tasks.md` into `## Implementation` and `## Audit and Verification`. Across all settled children, execute fixes in parallel/batch, marking `[x]` on implementation tasks only and skipping per-child test/visual-check loops.
4. Update `walkthrough.md` after the implementation batch completes.
5. Set the state to `VERIFYING`.

## VERIFYING

1. Run the applicable verification/audit checks in batch across all implemented deliverables (backend tests, DB tests, visual browser checks against approved `evidence/` illustrations, document renders, etc.).
2. Add failed criteria or gaps to `tasks.md` under `## Added` and apply targeted fixes.
3. Return to `EXECUTING` only for targeted fixes when any criterion fails.
4. Record passing evidence and check off `## Audit and Verification` tasks.
5. Set the state to `DONE` when all criteria pass.

## Close

1. Confirm all nested `children/` sessions are closed before closing a parent session as `DONE`.
2. Finalize the walkthrough with a detailed chronological record and the outcome in its first sentence, which becomes the archive index entry.
3. Record limitations and deferred work in the walkthrough.
4. Fold the Maestro session's handoffs into the walkthrough and delete them.
5. Run `python3 scripts/sessions.py close <session> <STATE> "<note>"` immediately; do not wait for a new task. Archiving or parking a parent session moves its nested `children/` tree atomically.

## BLOCKED

1. Mark the affected task `[!]`.
2. Record the exact blocker and required input.
3. Notify the user.
4. Continue independent tasks when authorized and safe.
5. Restore the prior state when the blocker clears.

## Archive and retention

1. `sessions.py close` and `sessions.py stale --apply` move the closed session folder to `sessions/archive/` and rewrite `sessions/archive/INDEX.md`.
2. Active and dormant sessions keep their screenshots and evidence inside `<session>/evidence/` in Git; never delete screenshots from active or dormant sessions.
3. Archived sessions are retained on disk for 14 days. After 14 days, `sessions.py prune --apply` compresses them by summarizing them in prose (not zipping) into `sessions/archive/summary/` and removes all screenshots and individual >14-day folders.
4. `sessions/archive/summary/` holds at most 3 summary folders; when a fourth summary is needed, the oldest summaries are merged so at most 3 summary folders remain.
5. Do not edit an archived Maestro session.
6. Archiving applies exclusively to Maestro sessions under `.agents/brain/sessions/`; never archive chats or workers (manage worker and chat stop, close, and deletion through `coordinator/SKILL.md`).

## Dormant

1. Park a session only when the user defers its work or ties it to a future condition.
2. Run `python3 scripts/sessions.py dormant <session> "<reason>" --wake "<condition>"`. The command writes `wake.md` with the reason, the conditions, and a history line, sets `## State: DORMANT`, and moves the folder to `sessions/dormant/`.
3. Use these condition forms:

| Form | Met when |
|---|---|
| `date: YYYY-MM-DD` | The current date is on or after the date. |
| `after: <session> closes` | The named session is in the archive or its index. |
| `exists: <project path>` | The path exists in the project. |
| Plain words | The agent judges it from current evidence and reports the evidence. |

4. A session with no condition is ready whenever no active session remains open.
5. `sessions.py stale --apply` moves an active session whose state is `DORMANT` to `sessions/dormant/` instead of closing it.
6. `sessions.py close`, `stale`, and `prune` never act on `sessions/dormant/`.
7. Run `python3 scripts/sessions.py wake-check` after the last open active session closes. It reports `waiting`, `judge conditions`, `ready: auto-wake (approval_mode=true)`, or `ready: ask the user` for each dormant session.
8. Wake ready sessions according to `approval_mode`: in `true` mode, run `python3 scripts/sessions.py wake <session> "auto-wake under approval_mode=true"`; in `ask` or `false` mode, ask the user before running `python3 scripts/sessions.py wake <session> "<approval>"`. Waking restores the state the session was parked from, or `PLANNING`, appends to the history, and moves the folder back to `sessions/active/`.

## Resume

Read in this strict deterministic priority order (never write or rely on terse summaries in `goal.md`, `implementation_plan.md`, or `walkthrough.md`):

1. `goal.md` (if in a child session, read the child `goal.md` then the parent `goal.md`).
2. `tasks.md`.
3. `implementation_plan.md`.
4. `walkthrough.md`.
5. `.agents/MEMORY.md` (index only; then load only scope-matched `.agents/rulings/*.md` or `.agents/memory/*.md` files).
6. Continue the current `[/]` task or the first `[ ]` task.
