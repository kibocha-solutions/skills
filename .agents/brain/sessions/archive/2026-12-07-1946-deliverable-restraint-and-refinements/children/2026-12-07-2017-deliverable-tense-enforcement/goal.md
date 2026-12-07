# Goal: Enforce Document-Appropriate Tense and Modal Register in Maestro and Drafting Skills

## 1. User Intent and Verbatim Instructions

Parent goal: [../../goal.md](../../goal.md).

The user provided screenshot evidence ([evidence/present-tense-bug-example.png](evidence/present-tense-bug-example.png)) showing a legal/prescriptive document written in bare present reporting tense (`"2.1. The Form collects personal data..."`, `"2.4. Each question ... offers..."`, `"2.5. No question ... is required."`) instead of prescriptive/legal modals (`will collect` / `shall collect`, `will offer`, `will not be mandatory`), and requested an enforcement mechanism:
- **Maestro Tense & Register Specification:** Require the agent in Maestro (`goal.md` / `implementation_plan.md`) to determine and document the implicit tense and modal register required by the deliverable before drafting or editing:
  - **Legal / Legislative / Prescriptive Instruments:** Operative obligations, prohibitions, and permissions use `shall`/`shall not`/`may` (legislative) or `will`/`must`/`must not`/`may` (prescriptive) per `AGENTS.md` §9.2; never use bare present reporting tense for operative rules (e.g., `"The Form collects..."`). However, simple present **is** valid in legal prose when stating an existing physical or logical state of law (`"The requirements of article 9 of the constitution, as written, are not mandatory"`, `"Article 13 of the Enforcement Act permits..."`) or a present performative judicial order (`"The court hereby orders..."`). Context governs where present state/order applies versus prospective/modal rules.
  - **Proposals (Future / Prospective Work):** A proposed project does not exist yet—use prospective tense (`we plan to...`, `we will...`, `we intend to...`, `the project seeks to...`), never present reporting tense (`the project creates 300 million jobs`) and never redundant modal stacking (`will seek to`, since `seeks to` already carries prospective intent).
  - **Completed Past Work / Track Record:** Use past tense (`Phase 2 created over 300 jobs...`), never present reporting tense as if incomplete.
  - **Present Facts / Status Reports:** Simple present is reserved strictly for actual current facts or declaratory status reports.
- **Enforcement Mechanism:** Add explicit tense/register verification gates across `maestro`, `documentation`, `legalese`, and `human-writer` so bare present reporting tense in legal/prescriptive clauses, proposals, or past-work narratives is flagged and rejected before completion.

## 2. Falsifiable Success Criteria

- [ ] SC-1: `maestro/SKILL.md` and `maestro/references/goal-protocol.md` require documenting `Deliverable Tense and Modal Register` for every document/prose deliverable before drafting.
- [ ] SC-2: `documentation/SKILL.md`, `documentation/references/ngo-and-donor-narrative.md`, `legalese/SKILL.md`, `human-writer/SKILL.md`, and `human-writer/references/weak-ai-writing-patterns.md` explicitly ban bare present reporting tense in legal/prescriptive clauses, prospective proposals, and completed past-work statements, and include a pre-completion tense/modal verification gate.
