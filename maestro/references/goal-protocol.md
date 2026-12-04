# Goal Protocol

## Create `goal.md`

Create `goal.md` as a mandatory primary file for every non-trivial session, parent session, and child session. Capture the full will of the user, their explanation, and their context as closely as possible while meeting grammatical and quality standards. Write it as a self-contained, zero-context document (never a terse summary or personal to-do list) so any agent, including a weak model with no prior context, can read, comprehend, and execute solely from the session. Embed or link primary evidence directly inside the session (`evidence/` for UI or document-appearance screenshots, code snippets for code issues, text excerpts for document issues):

```markdown
# Goal: <Clear Outcome Title>

## 1. User Intent and Verbatim Instructions
<Full user will, explanation, context, and verbatim instructions. You may expand, clarify, or contextualize while staying as close to the user's request as possible and meeting grammar and quality standards. If this is a child session, include the scoped assignment and link the parent `../goal.md`.>

## 2. Problem Definition and Primary Evidence
<Thorough statement of what is broken, missing, or requested, and why, with embedded evidence so future agents do not have to hunt for it: code snippets, document text excerpts, or links to UI/page screenshots in `evidence/`.>

## 3. Non-Negotiable Constraints and Required Skills
- Required skills: <skill names/paths>
- Repository approval_mode: <ask | true | false>
- Explicit prohibitions and scope boundaries: <list>

## 4. Reference Assets and Evidence
- <Description>: `evidence/<file>` (kept inside the session folder in Git for active and dormant sessions)

## 5. Expected Results and Falsifiable Success Criteria
- [ ] SC-1: <What the right result looks like and exact observable outcome> | Verification: `<exact command or visual check>`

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
```

## Check progress

1. Count continuations since the last task became `[x]`.
2. Compare the count with `stall_turns`.
3. Re-read `goal.md`, `implementation_plan.md`, and the active task when the threshold is reached.
4. Split the stalled task into smaller tasks.
5. Record the split in `tasks.md` and `walkthrough.md`.
6. Continue with the first new task.

## Check quality

1. Count retries of the same logical task.
2. Track failed checks after a task was marked `[x]`.
3. Reopen the failed task when the threshold is reached.
4. Record the failure pattern and corrected approach.
5. Revise the affected plan section.
6. Run the revised verification path.

## Check scope

1. Count original tasks.
2. Count tasks under `## Added`.
3. Calculate the added-task percentage.
4. Check the repository `approval_mode` (`sessions.py approval`): in `true` mode, record and execute bounded in-repository additions in `walkthrough.md`; in `ask` mode, stop when added scope crosses the approved threshold; in `false` mode, stop before any added work.
5. Report the original count, added count, percentage, and added scope when stopping.
6. Ask the user whether to accept, trim, or separate the added work when stopped under `ask` or `false` mode, and continue after the decision.

## Update the goal

1. Change the objective or success criteria only after the user changes the scope or outcome.
2. Add a dated change-log entry.
3. Update the plan and tasks to match.
4. Do not lower a success criterion to make failed work pass.
