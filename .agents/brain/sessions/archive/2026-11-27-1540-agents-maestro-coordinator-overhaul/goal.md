# Goal: Overhaul AGENTS.md, Coordinator, Maestro, Steward, and .agents Architecture

## 1. User Intent and Verbatim Requirements

1. **Coordinator Heartbeat and Tool-Adaptive Scheduling**:
   - Replace the graduating wake timer (`1m -> 3m -> 5m -> 12m -> 15m -> 30m`) with a single fixed heartbeat:
     - **60 minutes (1 hour)** safety heartbeat when the host environment supports reactive messaging or completion callbacks for thread or sub-agent workers (relying on messaging over frequent polling, using the 1-hour beat to remind the agent of `goal.md`, verify skill compliance, check usage, and confirm nothing stalled).
     - **30 minutes** active heartbeat when the host lacks reactive worker messaging or completion callbacks.
     - Retain **`90m-120m`** user-blocked wake ONLY when waiting exclusively on the user with zero parallel work remaining; cancel all timers immediately upon completion.
   - Fix the overly narrow one-shot and mutual-exclusivity scheduling instruction:
     - Instruct the agent to first inspect and get familiar with the scheduling and task-management tools exposed in its runtime and their limitations, and work within them.
     - If the tool requires recursive/recurring scheduling, use it recursively for heartbeats, or schedule recursively at usage-limit reset time and kill it immediately upon waking so it fires once.
     - If the tool only supports single-fire timers that auto-kill after firing, use it directly for one-shot wakes, and for the periodic heartbeat the agent takes charge and restarts the next single-fire timer every time it wakes.
     - Maintain logical mutual exclusivity (at most one active heartbeat/wake timer at a time).
   - Define a **minimum verification checklist** that every heartbeat AND every wake timer (since a wake timer is also a form of heartbeat) must execute:
     - Re-read the active Maestro session cleanly in priority order.
     - Verify work is still moving in the direction the user requested.
     - Verify no required skill or rule has been violated since the last beat.
     - If acting as coordinator, inspect all workers: assign idle workers if work remains; unblock stalled workers from repo authority; if a worker is waiting on the user and other independent work remains, notify the user of the exact blocker AND wake/assign a different worker to handle unblocked parallel work while waiting for the user's instruction.
   - Add a **3-tier usage-limit fallback**:
     - Tier 1: Exposed platform tool/CLI/metadata.
     - Tier 2: If unavailable via tool call, dispatch a sub-agent (such as `browser`) or worker to search the web to see if remote connection or a web dashboard is supported for the device, then open the local browser and navigate to it to check usage limits.
     - Tier 3: If still unavailable, continue cleanly without worrying and let the user notify when to stop.
   - Add **Worker vs. Sub-Agent Clarity and User Channel Override**:
     - Clarify that a **worker** (or **chat**) is a separate thread or chat, and a **sub-agent** is an internal sub-agent.
     - When the user explicitly requests or invokes a worker, that overrides any skill default (even if the circumstance would normally warrant a sub-agent), and vice versa.

2. **Maestro Parent/Child Sessions, First-Class `goal.md`, Anti-Summary Standard, and Reading Priority**:
   - Support nested **parent and child sessions** (`children/<child-slug>/` with `session.json`).
   - Elevate **`goal.md`** to a mandatory primary file housing detailed user instructions or tracked goal intent.
   - Prohibit summary-style writing in `goal.md`, `implementation_plan.md`, and `walkthrough.md`; require clean detailed instructions, relevant assets (screenshots in `~/.agents/evidence/...`), clear problem definition, proposed/approved solutions, and detailed execution plans so weak/credit-saving workers never have to guess user intent.
   - Enforce a strict **reading priority order**: (1) `goal.md` -> (2) `tasks.md` -> (3) `implementation_plan.md` -> (4) `walkthrough.md` -> (5) `.agents/MEMORY.md` (plus scope-matched Tier 3 rulings/memory only).

3. **Harmonized Rulings/Memory and Two-Tier `.agents` Governance**:
   - Standardize `~/.agents/` (device-local store, including `cache/` 30d) and `<repo>/.agents/` (`MEMORY.md` <= 150 lines, `rulings/`, `memory/`, `rules/`, `brain/`).
   - **Supersession and Stale-Ruling Hygiene**: When a user changes a ruling, rewrite the active ruling file in place with the new authoritative ruling and maintain a concise summarized `## Change Log` table inside it (unlike the ruling itself, the change log can be summarized so agents do not get curious and waste tokens reading superseded ruling files). Delete retired ruling files completely.
   - Extend `steward` to enforce `<repo>/.agents/` hygiene alongside `~/.agents/` store retention.

4. **Delivery**:
   - Complete all edits, verify cleanly, close/archive this Maestro session, commit in one single durable commit, push to `origin main`, and run `/bootstrap` across installed hosts.

## 2. Success Criteria

- [ ] SC-1: `AGENTS.md` updated and strictly < 2,500 words.
- [ ] SC-2: `coordinator` skill, references, prompts, examples, and evals updated with 60m/30m tool-adaptive heartbeat, worker vs. sub-agent override, minimum per-beat checklist, and 3-tier browser usage fallback.
- [ ] SC-3: `maestro` skill, references, and `sessions.py` updated with nested `children/`, mandatory `goal.md`, anti-summary standard, 1-to-5 reading priority, and rewrite-in-place rulings with summarized `## Change Log`.
- [ ] SC-4: `steward` skill, reference, and `steward.py` updated with `cache` store kind and `<repo>/.agents/` hygiene checks.
- [ ] SC-5: Repository `.agents/MEMORY.md` and `.agents/rulings/` harmonized, `graphify update .` run, session archived, single commit pushed to `origin main`, and `/bootstrap` verified.
