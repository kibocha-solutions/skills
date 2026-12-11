# Memory and Rulings Conventions

## Placement

```text
<project-root>/.agents/
├── MEMORY.md               # Tier 2 compact routing index (<= 150 lines)
├── rules/                  # Tier 1 static KV-cache-safe repo guardrails (<= 50 lines each)
│   └── <rule>.md
├── rulings/                # Tier 3 authoritative user rulings
│   └── R-NNN-<slug>.md
├── memory/                 # Tier 3 compact, atomic durable project facts
│   └── <topic>.md
├── resources/              # Optional: long-lasting reference docs, archives, specs, and static assets
│   └── <resource-or-subdir>
└── brain/                  # Maestro sessions, handoffs, approvals, and worker state
```

Role separation:

- `rules/`: static repository guardrails.
- `rulings/`: authoritative user rulings.
- `memory/`: compact, atomic durable project facts.
- `resources/`: long-lasting reference documents, archives, specifications, and static assets that outlive individual Maestro sessions.
- `brain/`: Maestro sessions, handoffs, approvals, and worker state.

Existing `.agents/` layouts without `resources/` remain valid without restructuring unless the user asks for one.

## Admission test

Save a ruling or memory fact only when all conditions pass:

1. The fact or ruling will matter beyond the current session.
2. It is not already explicit in current code, documentation, `AGENTS.md`, or a skill.
3. It would require meaningful work or user correction to recover.
4. It is stable enough to remain useful.
5. It contains no secret, internal URL, private strategy, or client-confidential content.

## Ruling file (`rulings/R-NNN-<slug>.md`)

```markdown
---
id: R-001
title: <short imperative title>
scope: <domain or path scope>
status: active
decided_at: YYYY-MM-DD
source_session: <maestro-session-slug or chat-ref>
---

## Ruling

<Exact, unambiguous user decision or constraint in full.>

## Change Log

| Date | Previous Position | New Position | Reason |
| :--- | :--- | :--- | :--- |
| YYYY-MM-DD | Initial ruling | <Current rule summary> | <Brief reason> |
```

## Supersession and stale-ruling hygiene

1. **Rewrite in place**: When the user changes a ruling on a later day, rewrite the ruling body in place inside the active `R-NNN-*.md` file with the new authoritative rule.
2. **Summarize only the change log**: Append one concise summarized row to the `## Change Log` table inside that ruling file (`Date | Previous Position | New Position | Reason`). Never leave separate superseded ruling files on disk (Git history preserves old text), so agents do not get curious and waste tokens reading obsolete files.
3. **Retire obsolete rulings**: If a ruling is completely retired with no replacement, delete its `R-NNN-*.md` file and remove its row from `MEMORY.md`.

## Topic file (`memory/<topic>.md`)

```markdown
---
name: <kebab-case-topic>
description: <one-line routing description>
type: user | feedback | project | reference
verified_at: YYYY-MM-DD
---

<durable fact, decision, preference, or reference>
```

1. Match `name` to the filename and keep one topic per file.
2. Lead with the durable fact and link related topics by relative Markdown link.

## Unified memory index (`MEMORY.md`)

1. Keep `.agents/MEMORY.md` strictly **<= 150 lines** as a compact routing index with two required tables and one optional table:
   - `## Active Rulings`: `| ID | Scope | One-Line Ruling | File |`
   - `## Project Memory`: `| Topic | Trigger / When to Read | Verified | File |`
   - `## Project Resources` (optional, when `.agents/resources/` is used): `| Resource | When to Read | Format / Scope | File |`
2. Link `.agents/resources/...` entries from `## Project Resources` (or from relevant `memory/<topic>.md` files) by relative path without duplicating resource contents in `MEMORY.md` or `memory/`.
3. Do not duplicate full ruling or topic bodies in `MEMORY.md`, and accept existing two-table `MEMORY.md` files without `## Project Resources` as valid.
4. Update `MEMORY.md` immediately whenever a ruling is rewritten, retired, a topic changes, or a long-lasting resource is added or removed.

## Write governance and KV-cache hygiene

1. In a coordinated team, only the coordinator writes to `.agents/rulings/`, `.agents/memory/`, and `.agents/MEMORY.md`; workers propose updates in their completion reports.
2. Never put dynamic timestamps, session IDs, or mutable counters into `AGENTS.md` or `.agents/rules/*.md` (keep the Tier 1 prefix static for KV-cache hits).
3. At session close, run a consolidation pass over `walkthrough.md` and `handoffs/` to promote durable rulings/facts and prune stale entries.
