# Delegation and Resource Controls

## Channel selection

Every agent applies these rules, with or without a coordinated team:

1. **Worker vs. sub-agent and user override**: A **worker** (or **chat**) is a separate thread or conversation; a **sub-agent** is an internal sub-agent running inside the current chat. When the user explicitly invokes or requests a **worker**, worker governs even if defaults below would suggest a sub-agent, and vice versa (when the user explicitly requests a **sub-agent**, sub-agent governs).
2. Do the work in the current chat by default when no delegation is needed.
3. Use a sub-agent for a bounded search, read, test, check, or routine edit whose result the current turn needs. Give it a complete brief and a lighter model.
4. Start a new worker chat only for independent work that outlives the current turn, needs the user's steering, or ends in its own branch, pull request, or repository change (unless the user explicitly requested a worker).
5. Never start a chat for part of the current task when no user override applies. Never start a sub-agent for a single command.
6. Keep at most two started chats running at once. Count a coordinated team's chats against the same limit.
7. Close each sub-agent when its result returns. Stop, close, or delete each started worker chat when its work is reported or merged (never archive workers or chats), and report any that cannot be closed or deleted.
8. In a coordinated team, let executors and inspectors request children through the coordinator, which approves within platform permissions, the chat limit, and shared usage limits.
9. Share the usage budget and the two-heavy-worker limit across the whole team, including nested agents, and record every active worker in the coordinator ledger.
10. Honor lower platform concurrency limits and do not represent a sub-agent as a visible chat.

## Model and budget

1. Inspect the available models and the child-creation tool's model-selection capability before dispatch.
2. Explicitly select an available lighter model such as Luna or Haiku for routine, well-defined work when it meets the required quality, tool, and authorization constraints.
3. Do not inherit the coordinator's model by default when an appropriate lighter model can be selected.
4. Reserve a stronger model for work requiring deeper judgment, difficult diagnosis, complex reasoning, or capabilities unavailable in the lighter model.
5. Record the selected model and the task-specific reason when selecting a stronger model; honor a user or runtime requirement that specifies a model.
6. When model choice is unavailable or no suitable lighter model is accessible, record the limitation and use an authorized available model; do not claim that a different model was selected.
7. Escalate or split an assignment when observed results show that the lighter model cannot meet the acceptance criteria.
8. Assign a named screen, state, check, expected result, and evidence to routine inspectors; make product judgments at the coordinator level.
9. Convert an accepted decision into a bounded change with exact behavior, constraints, and verification; assign it to a suitable lighter executor even when the task involves code.
10. Reassess an inherited or active model choice when the user changes the instruction; preserve partial work and reassign remaining work using supported controls.
11. Apply the model-selection principles to tasks beyond the examples; a task category alone does not require a stronger model.
12. Set a time or tool-call budget when the runtime supports enforcement.
13. Check material output at each review point and narrow or reassign stalled work.
14. Do not invent quota data or claim that a timeout proves completion.
15. Initiate the controlled pause in `references/heartbeat-and-wake.md` when team usage reaches a threshold in `SKILL.md` Section 4.

## Shared resources

1. Inventory existing services, data, ports, and working trees before work starts.
2. Assign one owner and record each shared service's purpose, state, and permitted operations.
3. Reuse authorized resources; do not create a separate container or service per worker.
4. Schedule at most two concurrent heavy operations across all chats and sub-agents.
5. Collect related audit findings before compatible fixes and refresh once for the batch when authorized.
6. Preserve shared data and obtain required maintenance authorization before service, schema, or data changes.

## Wake timer and persistence checklist

1. Inspect exposed scheduling, task-management, messaging, and usage tools at startup and adapt to the host's scheduler mode (`references/heartbeat-and-wake.md` Section 2); report scheduling as unavailable per `AGENTS.md` Section 12 only if no scheduling mechanism works.
2. Run a single fixed heartbeat (`60m` when the host supports reactive worker messaging/callbacks, `30m` otherwise) during active work, or a `90m-120m` (`1h 30m` to `2h`) user-blocked timer only when waiting exclusively on user action with zero parallel work remaining.
3. Enforce logical single-timer exclusion: cancel any existing heartbeat or wake timer before scheduling the next timer, kill any recurring one-shot emulation immediately on wake, re-arm single-fire heartbeats on every beat while work remains, and cancel all timers when work completes.
4. Use the 3-tier usage fallback (`references/heartbeat-and-wake.md` Section 7: tool/CLI -> sub-agent/worker web search + local browser dashboard -> graceful continuation letting user notify). At a `95%` 5-hour or `98%` weekly threshold, persist state, cancel the active timer, and schedule a post-reset wake timer.
