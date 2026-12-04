# Goal

Update `AGENTS.md`, `legalese`, and `human-writer` to enforce strict deliverable-versus-chat separation, active user-context trimming, sensitive-data consent, zero-context conversational user communication, and register-threshold and role-aware legal gap governance, then commit, push, and run bootstrap alignment.

## User Request Summary

1. Update `legalese` so agents first determine whether they are drafting a new document or updating an existing one, enforce any specified register threshold (rewriting offending text in full rather than excusing it as user text or patching cosmetically), match any higher register already present in an existing document, treat legal instruments as both flairy and functional without guessing cadence (reading references, examples, and searching the web), set constitutions to Archaic and contracts to start at Sovereign, perform role- and authority-aware legal gap analysis (compliance/illegality advice for subordinates without modification authority; loophole/standing-gap closure for drafters with authority), illustrate with non-exhaustive scenarios, and report gaps in chat with four parts (what was caught, the problem it causes, what it leads to, and the proposed solution).
2. Update `AGENTS.md` to enforce zero-context conversational user communication (tailored to a user who has not read the underlying code or text, backed by primary evidence, without meta-announcements like "I will now explain assuming you don't have context") while staying below 2,500 words.
3. Update `AGENTS.md`, `legalese`, and `human-writer` to enforce strict deliverable-vs-chat separation: forcibly strip user chat explanations, strategic rationale, future plans, chat-style warnings/concerns, compliance-gap admissions, and user-blaming statements from deliverables (anything the user can copy, download, save, or distribute); raise all concerns in chat; and require explicit user consent before inserting any sensitive item (never offering unrequested data).
4. Work with `skill-creator`, verify all deliverables, commit, push, and run `bootstrap`.

## Required Skills

- `skill-creator`
- `legalese`
- `human-writer`
- `maestro`
- `steward`
- `ci-cd`
- `bootstrap`
- `graphify`

## Acceptance Criteria

1. `AGENTS.md` remains below 2,500 words and enforces deliverable-vs-chat separation, forcible context trimming, strict sensitive-data consent, and zero-context conversational user communication.
2. `legalese/SKILL.md` remains below 500 lines and enforces new-vs-existing detection, register threshold full-rewrite vs. higher-register preservation, Archaic constitutions / Sovereign-floor contracts, flairy-and-functional cadence verification (including web search), role-aware gap analysis, four-part gap reporting in chat, and deliverable-vs-chat separation.
3. `legalese/references/register-guide.md`, `legalese/references/post-drafting-checklist.md`, `legalese/examples/gap-and-authority-scenarios.md`, and `legalese/evals/evals.json` align with the updated skill rules and explicitly mark scenarios as illustrative, not closed grounds.
4. `human-writer/SKILL.md` remains below 500 lines and enforces deliverable-vs-chat separation, forcible context trimming, and sensitive-data consent.
5. `steward.py check` passes with zero findings, `graphify update .` succeeds, changes are committed and pushed, and `bootstrap` alignment scripts and verification checks pass.
