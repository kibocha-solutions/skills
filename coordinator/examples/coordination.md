# Coordination Examples

## Bounded assignment

Bad: “Audit the application and fix everything.”

Good: “Inspect the candidate table in the existing browser tab. Record sort steps, observed row order, expected order, and screenshots. Do not change code or restart services. Return DONE or BLOCKED with evidence after the seven listed columns are checked.”

## Independent verification

Bad: The executor changes the comparator and declares its own fix accepted.

Good: The executor reports the changed file and focused checks. The coordinator asks the inspector who found the issue to repeat the original browser steps against the refreshed service.

## Coordinator succession

Bad: A second coordinator begins assigning work while the first continues to lead.

Good: The current coordinator reserves a chat slot, transfers the ledger, receives acknowledgment, names the successor as the sole coordinator, informs the user, and stops its own coordinator work.

## Task IDs and cleanup

Bad: Assign `1000` to an executor, reuse `1003` while its inspector still exists, or count only inspectors in the child bucket.

Good: Assign `0000` to the coordinator, `1000` to an inspector, and `2000` to an executor. The inspector requests a child from the coordinator. After approval and completion, the inspector preserves evidence, confirms deletion through an authorized platform capability, and releases the child's ID. When retained child tasks exceed ten, the coordinator removes up to seven eligible completed children across both worker roles, subject to the cleanup rules.

## Coordinator rollover

Bad: Create a new `0000` while the old `0000` still exists, or delete the active `0009` before the handoff.

Good: Coordinator `0009` preserves the handoff and deletes eligible retired predecessors. After the old `0000` is confirmed deleted and a slot is free, `0009` creates a new `0000` with instructions to delete `0009`. The successor acknowledges the handoff, assumes coordination, waits for `0009` to stop, and confirms its deletion.

## Reporting completion and blockers

Bad: A child finishes its inspection and leaves its findings only in its own chat. Another worker waits for credentials without notifying anyone.

Good: The child messages its parent with its result and evidence. The parent acknowledges and forwards the outcome to the coordinator. A worker needing credentials sends its parent a blocker describing the required access without including a secret; the coordinator requests user action through the authorized channel.

## Child model selection

Bad: Launch a routine screenshot inspection with the coordinator's powerful model merely because it is the inherited default.

Good: Select Luna or Haiku explicitly when available and capable of performing the bounded inspection. If only a stronger model has the required browser access, record that limitation and select an authorized model with the necessary tools.

## Parent question routing and Worker Rules

**Good:**
The coordinator records the sub-agent in `.agents/brain/workers.json` and tells it: "You are a worker under coordinator 0000. Presume the user is exclusively with me and will not see your chat or catch unforwarded issues. Send ALL questions, blockers, and status reports to me without exception; pass these same Worker Rules to any child." When the worker asks whether to use `pytest` or `unittest`, the coordinator searches `.agents/MEMORY.md`, instructions, Maestro rulings, and `pyproject.toml`, sees `pytest` configured, and answers directly without bothering the user or asking for go-ahead. Only when a gated command physically requires the user's approval does the coordinator point the user to the exact worker ID (`2001`, `platform_id`, `subagent`, executor) and action required.

**Bad:**
A worker hits a minor naming question and tells the coordinator to ask the user, waits silently for go-ahead without messaging the coordinator, or the coordinator asks the user for routine go-ahead before resolving from repo files.

## Tool-adaptive heartbeat and minimum per-beat verification

**Good:**
On a host with reactive sub-agent messaging (`invoke_subagent`/`send_message`) and a recurring-only cron tool, the coordinator relies on reactive messages for task transitions and schedules one `60m` safety heartbeat. On each beat, it re-reads `goal.md -> tasks.md -> implementation_plan.md -> walkthrough.md`, audits `AGENTS.md` and required skills for violations, checks `.agents/brain/workers.json`, dispatches unblocked parallel work to another worker while notifying the user about a user-blocked worker, persists state, and checks usage. At `95%` 5-hour usage, it cancels the `60m` heartbeat, schedules a recurring job at `reset_time + 5m`, and kills that one-shot-emulated job as its very first action upon waking. On a single-fire-only host without worker messaging, the coordinator schedules a `30m` (`1800s`) timer and restarts the next `30m` timer on every beat until work finishes.

**Bad:**
Refusing to schedule any heartbeat because `DurationSeconds` is missing on a cron-only host, running two overlapping heartbeat timers simultaneously, skipping `goal.md`/skill-compliance checks on wake, or leaving a timer running after completion.

## User channel override (worker vs. sub-agent)

**Good:**
A bounded search would normally fit an internal sub-agent, but the user explicitly asks to "send a worker." The coordinator spawns a separate worker thread/chat, records it in `.agents/brain/workers.json`, and enforces Worker Rules. Conversely, when the user explicitly requests a sub-agent, the coordinator uses an internal sub-agent.

**Bad:**
Overriding the user's explicit request for a worker with an internal sub-agent merely because a default rule says sub-agents are for bounded tasks.

## Three-tier browser usage fallback

**Good:**
The coordinator checks `/usage` and finds it unavailable. It dispatches a `browser` sub-agent (or worker) to search the web for the active tool's web usage dashboard (such as `claude.ai/settings/usage`), navigates to it in the local browser to read the 5-hour/weekly percentages, and only if neither tool nor browser can read usage does it note the limitation once and continue working cleanly while relying on the user to notify when to stop.

**Bad:**
Stopping all work or nagging the user for manual quota checks before checking whether a web/remote usage dashboard is accessible in the local browser.

## User-blocked long wake timer (90m-120m)

**Good:**
All parallel work and verification are complete, and the only remaining step requires the user to approve an external account change or a gated command on worker `2001`. The coordinator persists state, cancels the active heartbeat, points the user to the exact worker and action, and schedules a `90m-120m` (`5400s-7200s`) wake timer. Once the user acts, it cancels the long timer and resumes the active heartbeat (`60m` or `30m`).

**Bad:**
Leaving another worker idle when independent parallel work exists, or stopping all timers when user-blocked work still needs resumption.

## Terminology: sessions, workers, and archiving

**Good:**
When the user says "archive the finished sessions", the agent uses `maestro/scripts/sessions.py` to move finished Maestro sessions into `.agents/brain/sessions/archive/` and leaves active worker chats untouched. When referring to conversations controlled by the coordinator, the agent calls them workers or chats and cleans up completed ones by stopping, closing, or deleting them.

**Bad:**
Calling a worker chat a "session", or closing or UI-archiving worker chats when the user asks to "archive" or refers to "sessions".
