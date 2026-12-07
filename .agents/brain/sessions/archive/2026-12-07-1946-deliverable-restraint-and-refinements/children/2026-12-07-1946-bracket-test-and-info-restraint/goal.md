# Goal: Bracket-Necessity Test, Anti-Context-Leaking, and Conservative Information Sharing

## 1. User Intent and Verbatim Instructions

Parent goal: [../../goal.md](../../goal.md).

The user specified item 4 and the underlying information-restraint conundrum:
- **Bracket-Necessity Test:** Whenever tempted to use parentheses/brackets to contextualize something, ask: *"Suppose I did not use that bracket, would the text still make sense without it?"* If yes, do **not** use the bracket. Every agent/child doing `human-writer` work must apply this test.
- **Conservative Information Sharing & Anti-Context-Leaking:** Agents must recoil from volunteering information merely because they hold it in context or attached documents. They must never:
  - Insert parenthetical credentials, registration numbers, auditor names, or grant figures (`(CPA-K 209/19)`, `$300,000,000 grant`) when the form already attaches the audited report and did not expressly ask for them in prose.
  - Volunteer self-defeating "transparency" admissions (`"Despite our organisation being incorporated a few weeks ago..."`) or act as morality police trying to "expose" perceived eligibility gaps inside a deliverable (concerns belong in chat; unlawful conduct triggers refusal, not sabotage).
  - Include any factual detail unless it is **expressly approved by the user** OR **unambiguously and expressly requested by the form/template (never implicitly)**—and even when requested by a form, sensitive particulars must be confirmed with the user first due to scam/phishing risk.

## 2. Problem Definition and Current Gap in Existing Rules

Currently:
- `human-writer/SKILL.md` §3.11–3.13 (lines 37–39) trims chat rationale, warnings, and unconsented sensitive particulars (`identification numbers, certificates, contacts, auditors, financial details`), and `AGENTS.md` §8.2 / §9.5–9.7 cover deliverable separation.
- **What is still missing:**
  1. No explicit **bracket-necessity test** in `human-writer/SKILL.md` or `human-writer/references/weak-ai-writing-patterns.md`.
  2. No explicit rule banning **unsolicited boasting / redundant attachment-echoing** (repeating details already shown in uploaded certificates or audited reports when the form prose did not expressly ask for them).
  3. No explicit prohibition on **morality-policing / self-sabotaging "transparency" admissions** inside deliverables (versus raising concerns in chat or refusing unlawful requests).
  4. No explicit **default-recoil standard**: information enters a deliverable *only* on express user approval or unambiguous, express form request (never implicit), with sensitive items still confirmed with the user for scam risk.

## 3. Falsifiable Success Criteria

- [ ] SC-1: `human-writer/SKILL.md` and `human-writer/references/weak-ai-writing-patterns.md` enforce the bracket-necessity test ("would the text make sense without this bracket? If yes, omit it") and include it in the pre-completion checklist.
- [ ] SC-2: `human-writer/SKILL.md`, `documentation/references/ngo-and-donor-narrative.md`, and `AGENTS.md` §8.2/§9.5 explicitly enforce conservative information sharing (recoil by default; include only on express user approval or unambiguous, express form request; confirm sensitive items for scam risk) and prohibit unsolicited "transparency" admissions, attachment-echoing boasts, and morality-policing in deliverables.
