# Heartbeat and Wake Prompt Templates

## 1. Active heartbeat prompt (`60m` messaging-first / `30m` polling)

```text
HEARTBEAT (<60m messaging-first | 30m polling>):
1. Clean Maestro resumption: Re-read goal.md (and parent goal.md if child) -> tasks.md -> implementation_plan.md -> walkthrough.md -> latest handoff in .agents/brain/handoffs/.
2. Direction check: Confirm active tasks and worker outputs are still moving strictly toward the user's requested outcome in goal.md.
3. Skill compliance audit: Re-read AGENTS.md, .agents/MEMORY.md (and scope-matched .agents/rulings/*.md), approval_mode, and required SKILL.md files. Confirm zero skill or rule violations occurred since the last beat; remediate any violation before continuing.
4. Worker orchestration: Inspect .agents/brain/workers.json, manage_subagents, swarm, and manage_task.
   - If a worker is idle and work remains: assign its next bounded task immediately.
   - If a worker is stalled/silent: resolve its blocker from repo authority and unblock it.
   - If a worker is waiting on the user and other independent work remains: notify the user of the exact blocker AND wake/assign a different worker to handle unblocked parallel work.
5. Persist state to tasks.md, walkthrough.md, .agents/brain/workers.json, and .agents/brain/handoffs/.
6. Check usage limits via the 3-tier fallback (tool/CLI -> sub-agent/worker web search + local browser dashboard -> continue cleanly if unavailable). If >= 95% (5h) or >= 98% (weekly), persist state, cancel this heartbeat, and schedule the post-reset wake timer.
7. Timer maintenance:
   - If all work is complete: cancel all heartbeat/wake timers and do not re-arm.
   - If blocked exclusively on user with zero parallel work: switch to the 90m-120m user-blocked wake.
   - If using a single-fire scheduler and work remains: re-arm the next single-fire heartbeat (60m or 30m).
```

## 2. User-blocked long wake timer prompt (`90m-120m`)

```text
USER-BLOCKED WAKE (90m-120m):
1. If this wake was scheduled recursively to emulate a one-shot timer, kill that recurring schedule first.
2. Re-read goal.md, tasks.md, implementation_plan.md, walkthrough.md, AGENTS.md, and .agents/MEMORY.md to confirm no skill violations and check whether any parallel work can now proceed.
3. Check whether the user has responded or completed the requested action.
   - If still waiting exclusively on user action and zero parallel work can proceed: re-schedule/maintain the next 90m-120m (5400s-7200s) wake timer, state "waiting on user action" with the exact worker/action pointer, and end the turn.
   - If unblocked or parallel work exists: cancel this timer, dispatch the work, and resume the active heartbeat (60m or 30m).
```

## 3. Post-reset wake timer prompt (`95%` 5-hour / `98%` weekly)

```text
POST-RESET WAKE TIMER:
1. If this wake was scheduled recursively to emulate a one-shot timer, kill that recurring schedule immediately.
2. Confirm the governing usage window has reset (using the 3-tier fallback) and no other heartbeat/wake timer is active.
3. Re-read goal.md (and parent goal.md if child), tasks.md, implementation_plan.md, walkthrough.md, AGENTS.md, coordinator/SKILL.md, .agents/MEMORY.md, .agents/brain/workers.json, .agents/brain/approvals.json, and the latest handoff file in full; verify zero skill violations.
4. Resume the active heartbeat (60m with worker messaging or 30m polling) and continue from the exact Next Action recorded in the handoff file.
```
