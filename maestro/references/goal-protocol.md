# Goal Protocol

## Create `goal.md`

Create `goal.md` as a mandatory primary file for every non-trivial session, parent session, and child session. Write it in full detail (never as a terse summary) so any worker, including weaker credit-saving models, can execute without guessing user intent:

```markdown
# Goal: <Clear Outcome Title>

## 1. User Intent and Verbatim Instructions
<Full user instructions or tracked goal intent. If this is a child session, include the scoped assignment and link the parent `../goal.md`.>

## 2. Problem Definition
<Clear statement of what is broken, missing, or requested, and why.>

## 3. Non-Negotiable Constraints and Required Skills
- Required skills: <skill names/paths>
- Repository approval_mode: <ask | true | false>
- Explicit prohibitions and scope boundaries: <list>

## 4. Reference Assets and Evidence
- <Description>: `<~/.agents/evidence/<project>/<session>/<file>>`

## 5. Falsifiable Success Criteria
- [ ] SC-1: <Exact observable result> | Verification: `<exact command or visual check>`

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
