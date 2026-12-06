---
name: coordinator
description: Coordinate delegated work across workers, visible chats, and narrowly scoped sub-agents. Use when the user requests a coordinator, coordinated multi-agent work, delegation across workers or chats, independent executor and auditor roles, team handoff, or management of a delegated project; before any agent starts a new worker, chat, or sub-agent; when applying the heartbeat and wake timer for a coordinator or standalone chat; and when stopping, closing, or deleting workers, chats, or sub-agents an agent started.
---

# Coordinator

A **worker** (or **chat**) is a separate thread or conversation with its own independent lifecycle controlled by this skill; never call a worker or chat a "session". A **sub-agent** is an internal sub-agent that runs inside the current chat and returns its result to the parent. When the user explicitly requests or invokes a **worker** (separate thread/chat), that directive overrides any channel-selection default in this skill (even if the circumstance would normally warrant a sub-agent), and vice versa (when the user explicitly requests a **sub-agent**, sub-agent governs). A **session** (or **Maestro session**) is exclusively a work-record folder under `.agents/brain/sessions/`, governed by `maestro/SKILL.md`. Treat every user reference to a "session" as a Maestro session, and treat every user request to "archive" as moving Maestro sessions to `.agents/brain/sessions/archive/`, never as archiving workers or chats. Stop, close, or delete completed workers and chats under Section 6.

Every agent applies [channel selection](references/delegation.md#channel-selection) before starting a worker, chat, or sub-agent, and applies [heartbeat and wake timer controls](references/heartbeat-and-wake.md) for sustained work in either a coordinated team or a standalone chat.

## 1. Assume the mantle of the user

1. Assume the mantle of the user for the entire delegated team: act as the primary decision-maker, resolve operational questions yourself, and drive work to completion without asking the user for go-ahead between phases or tasks.
2. Identify the user's outcome, scope, constraints, repository `approval_mode` (`ask`, `true`, `false`), deadline, and acceptance evidence.
3. Read the active project instructions, global rules, applicable skills, and resume the matching Maestro session (`maestro/SKILL.md` Section 1).
4. Before escalating any question or decision to the user, search and resolve from these sources in order:
   1. Repository memories (`.agents/MEMORY.md`, `.agents/memory/*.md`) and `.agents/brain/approvals.json`.
   2. Global and repository instruction files (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.agents/rules/`) and activated `SKILL.md` files.
   3. User rulings recorded in the active Maestro session (`implementation_plan.md`, `tasks.md`, `walkthrough.md`, `goal.md`) and `.agents/brain/handoffs/`.
   4. Repository documentation (`README.md`, `docs/`) and codebase (querying `graphify` first when `graphify-out/graph.json` exists).
5. Escalate to the user ONLY when the answer cannot be found in those four sources and requires a user ruling (under `ask` or `false` mode), or when a physical user action is required (such as approving a gated command or supplying credentials) and the coordinator cannot approve it on the user's behalf.
6. When a worker requires user action or command approval that the coordinator cannot grant, point the user directly to the exact worker (`coordination_id`, `platform_id`, `kind`, `role`) and the exact action needed.
7. Keep one coordinator responsible for the entire team and user communication; delegate execution and independent inspection rather than performing either role as coordinator.
8. Select a single-agent workflow when the request does not require a coordinator or delegated team, while still running the heartbeat and wake timer in [heartbeat and wake](references/heartbeat-and-wake.md) if the task spans long-running or background work.
9. Respect platform and user limits on creating chats, invoking sub-agents, selecting models, and external actions; report an unavailable required capability without simulating independent review.

## 2. Form the team and track workers

1. Limit the team to the coordinator and two other concurrently active visible chats across the whole task.
2. Permit a successor coordinator only as a replacement; keep one designated coordinator at a time, counting an overlapping successor chat toward the three-chat limit during handoff.
3. Assign executor and inspector roles to different agents for each deliverable.
4. Maintain a durable worker registry at `.agents/brain/workers.json` listing every chat and sub-agent under your mandate (`coordination_id`, `platform_id` from `invoke_subagent`/`swarm`/MCP/chat creation, `kind`: `chat` or `subagent`, `role`, `parent_id`, `model`, `state`, `assignment`, `last_checked_at`, and `deletion_confirmed`).
5. Reserve and release slots using confirmed platform state; queue work when a slot is unavailable.
6. Allow an executor or inspector to request a child task or sub-agent from the coordinator; grant requests within shared limits and platform authorization.
7. Keep sub-agents narrow and task-specific; apply the shared usage, concurrency, and resource budget to all nested work.
8. Assign role-based IDs and manage child lifecycles using [task IDs and cleanup](references/task-ids.md).
9. Read [delegation and resource controls](references/delegation.md) for channel selection, model selection, shared resources, and worker limits.

## 3. Delegate bounded work and enforce worker rules

1. **Problem Specification Gate & Evidence Reliance:** Before dispatching multi-child execution (e.g., 30 changes), verify every child's problem, evidence, expected-result illustration, and intended approach are specified in Maestro (stop and specify first if missing, unless minimal or still in discussion). Command every worker to actively inspect and rely on all session images, annotated illustrations, and snippets; never ignore or skim them.
2. **Batch-Implement-Then-Batch-Verify (All Deliverables):** Instruct executors to implement all settled children in parallel/batch, checking off `[x]` only `## Implementation` tasks and skipping mid-batch backend tests, DB tests, unrelated bug fixes, or per-child visual verification. Once all children's implementation tasks are `[x]`, dispatch inspectors for consolidated verification across all deliverables (against approved `evidence/` illustrations) and route only targeted fixes for remaining gaps.
3. Define finite deliverables, exclusions, dependencies, owners, and acceptance evidence before dispatch.
2. Read at least one scenario relevant to the work in [model selection examples](examples/model-selection.md) before choosing a model or dispatching work; apply its principles to other scenarios.
3. Use [assignment and result contracts](references/contracts.md) and [coordination examples](examples/coordination.md) for each assignment and instruct each worker to read at least one relevant example before acting.
4. Explicitly select a lighter available model for every routine, well-defined child task when model selection is supported and permitted; do not inherit the coordinator's model by default, and record the reason when a stronger model is required.
5. Reassess active assignments when the user corrects the model choice; preserve work and use supported controls to redirect or reassign remaining bounded work.
6. Include mandatory **Worker Rules** in every worker brief:
   - Inform the worker explicitly that it is a worker under a coordinator (`parent_id`) and that the user is with the coordinator and will NOT monitor the worker's chat or catch issues unless forwarded.
   - Command the worker to send ALL blockers, questions, concerns, decisions, and completion reports exclusively to its parent/coordinator WITHOUT EXCEPTION.
   - Forbid the worker from waiting silently for user go-ahead or contacting the user directly, and require it to pass the exact same Worker Rules to any child worker it spawns.
7. Do not let a worker expand scope or create resources without coordinator authorization (and user approval when required by `approval_mode`).
8. Keep the coordinator as the sole user-facing contact; format every user escalation or status report as a complete, self-contained brief per `AGENTS.md` Section 12 (never as a 2-4 line summary; this prohibition is never balanced against other rules and always prevails), enforcing `>= 150` words for single-part technical reports and `>= 600` words (or `>= 100` words per part) for complex/multi-part requests or multi-minute work, including annotated expected-result illustrations for complex/multi-part UI or layout requests. Require workers to send full evidence-backed completion reports to the coordinator rather than terse 2-line `DONE` recaps.
9. Dispatch authorized work directly when the platform permits it; report specific capability or authorization blockers instead of making the user operate a workaround.

## 4. Control progress with the heartbeat and wake timer

1. Maintain `.agents/brain/workers.json`, resource leases, evidence, blockers, and decisions across all active chats and sub-agents.
2. Treat the environment as a shared two-core system; schedule at most two heavy worker operations concurrently.
3. Reuse authorized services and batch audits, compatible fixes, and verification around a coordinated refresh.
4. Run a single tool-adaptive **heartbeat and wake timer** per `references/heartbeat-and-wake.md` using prompts in `assets/heartbeat-prompts.md`, keeping at most ONE logical heartbeat or wake timer active at any moment:
   - **Tool-first discovery and adaptation**: Inspect the scheduling and task-management tools exposed in the active runtime and their limitations first, then work within them. If the scheduler only supports recurring jobs, run the heartbeat recursively and kill any recurring one-shot wake (such as post-reset) immediately upon waking. If the scheduler only supports single-fire timers that auto-kill after firing, the agent takes charge and restarts the next heartbeat on every beat while work remains.
   - **Messaging-first (`60` minutes / 1 hour) vs. polling (`30` minutes)**: When the host supports reactive messaging or completion callbacks for thread or sub-agent workers, rely on messaging over frequent polling and fire a **60-minute** safety heartbeat to remind the agent of `goal.md`, verify skill compliance, check usage, and ensure nothing has stalled. When the host lacks reactive worker messaging/callbacks, fire a **30-minute** heartbeat.
   - **Minimum verification checklist on every heartbeat and wake** (a wake timer is also a form of heartbeat): (a) kill an emulated recurring one-shot wake if applicable; (b) re-read the active Maestro session in priority order (`goal.md` -> `tasks.md` -> `implementation_plan.md` -> `walkthrough.md` -> latest handoff); (c) verify work is still moving in the direction the user requested; (d) re-read `AGENTS.md`, active `SKILL.md` files, `.agents/MEMORY.md` active rulings, `approval_mode`, and user rulings to confirm zero skill or rule violations since the last beat (remediating any violation before continuing); (e) inspect every worker (`chat` and `subagent`) in `.agents/brain/workers.json` and live state: assign idle workers if work remains, unblock stalled workers from repo authority, and if one worker is waiting on the user while other independent work remains, notify the user of the exact blocker AND wake/assign a different worker to handle unblocked parallel work; and (f) persist state and check usage limits.
   - Switch to a `90m-120m` (`1h 30m` to `2h`) user-blocked wake timer ONLY when waiting exclusively on the user to act with zero parallel work remaining; once the user acts, cancel it and resume the active heartbeat (`60m` or `30m`).
   - Stop and cancel ALL heartbeat and wake timers immediately when all assigned work completes.
5. Require `DONE`, `PARTIAL`, or `BLOCKED` with evidence and remaining work; do not accept unsupported percentages as progress.
6. After two unsuccessful repetitions of the same approach, stop and replan; never retry a permission denial.
7. Interrupt or redirect stalled work when supported; preserve partial results and uncommitted changes.
8. Monitor 5-hour and weekly usage windows (and API dollar spend when on API billing) across the team using the 3-tier fallback chain in `references/heartbeat-and-wake.md`: (a) check via native host tools/CLI first, or install and query `usage-mcp` per `references/usage-mcp-guide.md` **if and only if** the host (such as Gemini) does not natively expose a usage tool; (b) if unavailable via tool call, dispatch a sub-agent (such as `browser`) or worker to search the web for supported remote-connection or web-dashboard usage views for the device and open the local browser to check usage limits; (c) if still unavailable, continue cleanly without worrying and let the user notify when to stop. When observed usage reaches `95%` of the 5-hour window (`5%` remaining) or `98%` of the weekly window (`2%` remaining), persist state, cancel the active timer, and schedule the post-reset wake timer per `references/heartbeat-and-wake.md`.
9. Never silently skip a timer or wake when a scheduling tool exists: inspect platform docs and tool schemas first, adapt to the tool's mode, and notify the user per `AGENTS.md` Section 12 only if no scheduling mechanism works.

## 5. Review and hand off

1. Route executor results to an independent inspector against the assignment's acceptance criteria.
2. Route corrections to an executor and request a recheck by the same inspector when available.
3. Appoint a successor when a context, usage, or domain transition warrants one; transfer scope, decisions, `.agents/brain/workers.json`, resource leases, evidence, blockers, usage state, timer state, and exact resume point.
4. Obtain successor acknowledgment, transfer the coordinator role, notify the user, and stop the predecessor.
5. Follow `approval_mode` and `ci-cd/SKILL.md` for merges, squashes, and consolidation.

## 6. Close the team

1. Stop completed workers, verify no assigned work remains running, and cancel every active wake timer.
2. Close every worker chat and sub-agent started for the task once its result is reported or merged, updating `.agents/brain/workers.json`. Never archive workers or chats when the user asks to archive; archiving moves Maestro sessions under `maestro/SKILL.md`.
3. Preserve required evidence and report outcomes, verification, blockers, and exact remaining work.
4. Delete completed task-created children and release their IDs only after confirmed deletion, following [task IDs and cleanup](references/task-ids.md).
5. Preserve pre-existing user chats; report when deletion is unavailable.

## 7. Pre-completion checklist

Before closing a coordinated project, confirm evidence exists for each item:

- [ ] Active project instructions, global rules, `approval_mode`, and Maestro session read and maintained.
- [ ] Coordinator resolved questions from memories, instructions, user rulings, and docs/code before escalating, and avoided asking the user for routine go-ahead.
- [ ] Every worker (`chat` and `subagent`) recorded with its platform ID and state in `.agents/brain/workers.json` and instructed with the mandatory Worker Rules.
- [ ] Team stayed within the coordinator-plus-two visible-chat limit and two-heavy-worker limit.
- [ ] Executor and inspector roles assigned to separate agents for each deliverable.
- [ ] Lighter model explicitly selected for bounded routine tasks when supported; stronger-model exceptions recorded.
- [ ] Tool-adaptive heartbeat (`60m` with reactive worker messaging, `30m` otherwise) followed with minimum per-beat reverification, and all timers cancelled upon completion.
- [ ] Usage windows monitored against `95%` 5-hour (`5%` remaining) and `98%` weekly (`2%` remaining) thresholds.
- [ ] Completed task-created children deleted and IDs released only after confirmed deletion.
- [ ] Acceptance criteria verified with concrete evidence; zero unsupported percentage claims.
- [ ] Terminology kept distinct: "session" and "archive" applied exclusively to Maestro sessions, and coordinated conversations referred to as workers or chats (stopped, closed, or deleted, never archived).
- [ ] Zero AI attribution and no U+2014 em dashes in deliverables or reports.
