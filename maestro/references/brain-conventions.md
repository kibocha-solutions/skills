# Brain Conventions

## Directory layout

```text
<project-root>/.agents/
├── MEMORY.md               # Compact Tier-2 routing index (<= 150 lines)
├── rules/                  # Static repository guardrails
├── rulings/                # Authoritative user rulings
├── memory/                 # Compact, atomic durable project facts
├── resources/              # Optional: long-lasting reference docs, archives, specs, and static assets
└── brain/                  # Maestro sessions, handoffs, approvals, and worker state
    ├── approvals.json
    ├── workers.json
    ├── handoffs/
    └── sessions/
        ├── active/
        ├── dormant/
        └── archive/
```

Existing `.agents/` layouts without `resources/` remain valid; do not restructure existing repositories unless explicitly requested.

## Session name

Use `YYYY-MM-DD-HHMM-<slug>`.

1. Use local time.
2. Use two to five lowercase words.
3. Separate words with hyphens.
4. Describe the task.
5. Do not use generic slugs such as `task` or `work`.

## Session layout

```text
<session>/
├── session.json
├── meta/
├── evidence/
├── goal.md
├── implementation_plan.md
├── tasks.md
├── walkthrough.md
├── wake.md
└── children/
    └── YYYY-MM-DD-HHMM-<child-slug>/
        ├── session.json
        ├── meta/
        ├── evidence/
        ├── goal.md
        ├── implementation_plan.md
        ├── tasks.md
        └── walkthrough.md
```

1. Require `goal.md`, `implementation_plan.md`, `tasks.md`, and `walkthrough.md` for every non-trivial, parent, or child session, written as comprehensive, self-contained, zero-context documents (never personal to-do lists or terse summaries) with embedded evidence (UI screenshots, code snippets, document excerpts, or page screenshots), full plans, expected results, verification steps, and checkable tasks.
2. Use `meta/` for text sources and research notes. Keep screenshots, page renders, and verification evidence for active and dormant sessions inside `<session>/evidence/` so they are carried into Git and never deleted by `steward`. Link them from `goal.md`, `implementation_plan.md`, and `walkthrough.md`.
3. Use `children/` for delegated child workstreams under a parent session; record `role` (`parent` or `child`), `parent`, `children`, and `owner_worker` in `session.json`.
4. Let `sessions.py dormant` create `wake.md`; it exists only for a session that has been parked.
5. Keep generated binaries and downloaded datasets out of version control.

## Handoffs

1. Store handoffs in `.agents/brain/handoffs/`.
2. Name each handoff `YYYY-MM-DD-HHMM-<slug>.md`.
3. Record the objective, current task, completed work, changed files, verification, blockers, and next action.
4. Create a handoff before moving substantial unfinished work to another task or chat.
5. Do not use a handoff as permanent policy.
6. Fold a handoff into its Maestro session's walkthrough and delete it when that Maestro session closes.

## Multiple sessions

1. List every active session before creating a new one.
2. Match by objective before slug.
3. Keep independent tasks in separate sessions.
4. Do not merge sessions.
5. Close sessions under the rules in [session lifecycle](session-lifecycle.md#close).

## Persistent approval and worker state

1. `approvals.json` records the repository's active approval mode (`ask`, `true`, or `false`), synced with `~/.agents/steward/approvals.tsv` through `sessions.py approval` and `steward.py approval`.
2. `workers.json` records every worker chat and sub-agent under an active coordinator, including coordination ID, platform identifier, channel kind (`chat` or `subagent`), role, parent ID, model, current state, and deletion confirmation.

## Version control

1. Keep `.agents/brain/`, `.agents/memory/`, `.agents/rulings/`, `.agents/rules/`, and `.agents/resources/` in version control unless the project policy says otherwise (for large reference archives, use `.gitignore` or Git LFS per project policy rather than moving them into session folders).
2. Ignore only reproducible generated artifacts within session `meta/` folders.
3. Use `.gitattributes` `export-ignore` for distributions that must omit agent files.
4. Do not remove project continuity files merely to prepare a client export.
