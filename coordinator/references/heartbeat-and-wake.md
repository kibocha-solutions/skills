# Heartbeat, Wake Timer, and Usage Monitoring Procedure

## Contents

1. Startup tool discovery and capability inventory
2. Logical single-timer exclusion and tool adaptation
3. Minimum verification checklist (every heartbeat and wake)
4. Active-work heartbeat (`60m` messaging-first vs. `30m` polling)
5. User-blocked long wake timer (`90m-120m`)
6. Post-reset wake timer (`95%` 5-hour / `98%` weekly)
7. Three-tier usage-limit fallback chain
8. Exact persistence mechanism and unavailable capability reporting

## 1. Startup tool discovery and capability inventory

At the start of a chat, before dispatching sustained work:

1. Inspect the scheduling, task-management, messaging, and usage-check tools exposed in the active runtime (schemas, parameters, recurrence vs. single-fire behavior, auto-kill rules, and cancel/kill commands).
2. Determine whether the host supports:
   - **Reactive worker messaging/callbacks** (`send_message`, `invoke_subagent`, `swarm`, or thread callbacks where workers push responses back to the parent).
   - **Recurring schedules** (cron or interval jobs that repeat until killed), **single-fire timers** (one-shot timers that fire once and auto-kill), or **both**.
3. Attempt to read the current 5-hour and weekly usage percentages and their next reset timestamps using Section 7.
4. Only report scheduling as unavailable (per Section 8) if *no* scheduling mechanism works after inspecting exposed tools and attempting to adapt.

## 2. Logical single-timer exclusion and tool adaptation

At most ONE logical heartbeat or wake timer may be active for a coordinator or standalone chat at any moment. Adapt to the host's exposed scheduling tool rather than refusing to schedule when a specific parameter (such as `DurationSeconds`) is absent:

| Host Scheduler Capability | Active Heartbeat (`60m` or `30m`) | One-Shot Wake (Post-Reset / User-Blocked) | Single-Timer Exclusion |
| :--- | :--- | :--- | :--- |
| **Recurring-only** (cron or repeating schedule only) | Create one recurring schedule (`60m` messaging-first or `30m` polling); cancel it on completion or mode switch. | Create a recurring schedule targeting `next_reset_time + 5m` (or user-blocked interval) and **kill that schedule as the very first action upon waking** so it fires once. | List active schedules/tasks and kill any prior heartbeat/wake before creating the new one. |
| **Single-fire-only** (fires once and auto-kills) | Schedule one single-fire timer (`3600s` or `1800s`); **the agent takes charge and restarts the next single-fire timer on every beat** while work remains. | Schedule one single-fire timer for `next_reset_time + 5m` (or user-blocked interval); it auto-kills on trigger. | List active tasks and kill any prior heartbeat/wake before arming the next timer; do not re-arm on completion. |
| **Hybrid** (supports both recurring and single-fire) | Use a recurring schedule (or single-fire re-armed on each beat) at `60m` or `30m`. | Use single-fire `DurationSeconds`. | Cancel all prior heartbeat/wake timers before scheduling, and cancel all on completion. |

## 3. Minimum verification checklist (every heartbeat and wake)

A wake timer is also a form of heartbeat. On **every** heartbeat tick, user-blocked wake, and post-reset wake, execute these mandatory steps in order:

1. **Kill emulated recurring one-shot schedule (if applicable)**: If this wake was scheduled recursively to emulate a one-shot wake, cancel that schedule immediately.
2. **Clean Maestro resumption (Priority Read Order)**: Re-read the active Maestro session files in order: `goal.md` (and parent `goal.md` if in a child session) -> `tasks.md` -> `implementation_plan.md` -> `walkthrough.md` -> latest handoff under `.agents/brain/handoffs/`.
3. **Direction alignment check**: Verify that active work and recent worker outputs are still moving strictly toward the user's requested outcome in `goal.md`; correct any drift immediately.
4. **Required-skills and rules compliance audit**: Re-read `AGENTS.md`, `.agents/MEMORY.md` (plus any scope-matched `.agents/rulings/*.md`), `approval_mode`, user rulings, and every required `SKILL.md`. Confirm that **no required skill or rule has been violated** since the last beat; if any violation occurred, stop and remediate substantively before continuing.
5. **Coordinator worker orchestration** (when acting as coordinator): Inspect every worker (`chat` and `subagent`) in `.agents/brain/workers.json` and live platform state (`manage_subagents`, `swarm`, `manage_task`):
   - **Idle worker + remaining work**: Schedule/assign its next bounded task immediately.
   - **Stalled or silent worker**: Resolve its question or blocker from repository authority (`.agents/MEMORY.md`, `.agents/rulings/`, instructions, Maestro rulings, docs/code) and unblock or redirect it.
   - **Worker waiting on user + other independent work exists**: Notify the user of the exact blocker (`coordination_id`, `platform_id`, `kind`, `role`, exact action needed) AND **wake or assign a different worker** to handle unblocked parallel tasks while waiting for the user's instruction.
   - **Completed worker**: Route deliverables to an independent inspector, record evidence, and stop/close/delete completed children once verified.
6. **Persist state**: Update `.agents/brain/workers.json`, `tasks.md`, `walkthrough.md`, and `.agents/brain/handoffs/` (if handing off or pausing) per Section 6.
7. **Check usage limits and update timer**: Run Section 7; then cancel all timers if all work is complete, switch to Section 5 or Section 6 if blocked/at threshold, or ensure the active heartbeat remains armed (re-arming if single-fire).

## 4. Active-work heartbeat (`60m` messaging-first vs. `30m` polling)

1. **Messaging-first mode (`60` minutes / `3600` seconds)**: Default whenever the host supports reactive messaging or completion callbacks for thread/sub-agent workers. Rely on reactive worker messages for normal task transitions; use the 1-hour heartbeat purely as a safety net to remind the agent of `goal.md`, verify skill compliance, check usage, and catch silent stalls.
2. **Polling mode (`30` minutes / `1800` seconds)**: Use when the host lacks reactive worker messaging/callbacks or when monitoring background work without automatic completion callbacks.
3. On completion of all assigned work, cancel all active heartbeat/wake timers immediately.

## 5. User-blocked long wake timer (`90m-120m`)

Use the long wake timer ONLY when waiting exclusively on the user to act (such as approving a gated command or supplying credentials) and **zero** parallel, verification, or preparation work can be assigned to another worker:

1. Cancel any active heartbeat timer.
2. Persist state per Section 8, naming the exact worker (`coordination_id`, `platform_id`, `kind`, `role`) if applicable and the exact user action requested.
3. Schedule a wake timer between **90 and 120 minutes** (`5400` to `7200` seconds, or equivalent cron time) using the user-blocked template in `assets/heartbeat-prompts.md` (adapting per Section 2 if recurring-only).
4. On trigger, run Section 3. If still waiting exclusively on the user with no new user action, re-schedule/maintain the `90m-120m` wake and end the turn cleanly without nagging.
5. As soon as the user acts or responds, cancel the long wake timer and resume the active heartbeat (`60m` or `30m`).

## 6. Post-reset wake timer (`95%` 5-hour / `98%` weekly)

When observed team or coordinator usage reaches **95% of the 5-hour window** (`5%` remaining) or **98% of the weekly window** (`2%` remaining):

1. Stop dispatching new work and pause active workers cleanly, preserving partial results.
2. Persist all state immediately using Section 8.
3. Cancel any active heartbeat or user-blocked timer.
4. Compute target wake time `next_reset_time + 5 minutes` (`300` seconds buffer after the governing window resets).
5. Schedule the Post-Reset Wake Timer using the prompt in `assets/heartbeat-prompts.md` (adapting per Section 2: single-fire `DurationSeconds` if supported, or recurring schedule killed immediately on wake if recurring-only).
6. Compact context if the platform supports compaction, and report the controlled pause and wake timestamp to the user.
7. When the Post-Reset Wake Timer fires, execute Section 3 (killing the recurring schedule first if emulated), resume the active heartbeat (`60m` or `30m`), and continue from the recorded Next Action.

## 7. Three-tier usage-limit fallback chain

Check usage limits (subscription 5-hour/weekly windows and API dollar spend when on pay-as-you-go billing) at startup and on every heartbeat/wake using this order:

1. **Tier 1 (Native Host Tool / CLI / `usage-mcp`)**:
   - Query native platform usage tools or CLI commands first when the host exposes them (for example, Claude Code `/usage` and `/cost`, or Codex CLI `/status` and `/usage`).
   - Install and query the universal `usage-mcp` server ([usage-mcp guide](usage-mcp-guide.md)) **if and only if** the active host (such as Gemini or Antigravity) does not natively expose the required usage or API dollar-spend tool. Use `usage_get_status` for plan snapshots and live API dollar spend/balances (Anthropic, OpenAI, DeepSeek, OpenRouter), and `usage_record_spend` for pay-as-you-go models without a live billing API (Gemini, Jev, custom models).
   - If no universal tool fits the environment, build a custom MCP server from scratch per [usage-mcp guide](usage-mcp-guide.md#5-building-from-scratch-and-publishing-with-user-consent) and publish or register it only with explicit user consent.
2. **Tier 2 (Sub-Agent / Worker Web Search + Local Browser Dashboard)**: If usage cannot be determined via tool call:
   - Dispatch a sub-agent (such as `browser`) or worker to search the web and check whether remote connection or a web usage dashboard is supported for the active agent/device (for example, `claude.ai/settings/usage`, `platform.openai.com/account/usage`, or Google AI Studio / Cloud Console).
   - Open the local browser and navigate to that dashboard to inspect current usage limits and reset timestamps, and record observed plan windows via `usage_set_plan_window` when `usage-mcp` is active.
3. **Tier 3 (Graceful Continuation)**: If neither Tier 1 nor Tier 2 can access usage limits, do not worry or block on usage polling. Note the limitation once to the user, continue working cleanly, and rely on the user to notify when to stop.

## 8. Exact persistence mechanism and unavailable capability reporting

Persist durable state at every phase boundary, on every heartbeat/wake tick, before switching to a user-blocked or post-reset wake timer, and whenever compaction is near:

1. Update `.agents/brain/workers.json` with current `coordination_id`, `platform_id`, `kind`, `role`, `parent_id`, `model`, `state`, `assignment`, `last_checked_at`, and `deletion_confirmed` for every worker.
2. Update the active Maestro session (`tasks.md` and `walkthrough.md`).
3. Write or update a handoff note at `.agents/brain/handoffs/YYYY-MM-DD-HHMM-<slug>.md` containing **Objective**, **Current task**, **Completed work**, **Changed files**, **Verification**, **Blockers**, **Next action**, and **Usage and timer state** (last observed 5h/weekly percentages or Tier 3 fallback status, next reset time, active timer type, interval `60m`/`30m`/`90m-120m`, scheduling mode `recurring`/`single-fire`, and timer task ID).
4. Never silently skip a heartbeat or wake when a scheduling tool exists: inspect docs/schemas, adapt per Section 2, and notify the user per `AGENTS.md` Section 12 only if no scheduling mechanism works.
