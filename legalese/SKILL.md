---
name: legalese
description: Draft, edit, elevate, and audit legal instruments at Standard, Formal, Sovereign, or Archaic register. Use for constitutions, charters, contracts, policies, terms, annexes, supremacy clauses, severability clauses, legal precision, loophole analysis, structural fidelity, or register calibration. Default to Sovereign register.
---

# Legalese

## 1. Establish the drafting task

1. Determine first whether the task is drafting a new document or updating an existing document.
2. Identify whether the task is drafting, editing, redlining, or auditing.
3. Assess the user's role and modification authority (drafter or authority with power to amend versus subordinate or recipient without authority to alter the instrument).
4. Identify the instrument, jurisdiction, parties, legal hierarchy, operative date, and requested output.
5. Distinguish controlling text, user instructions, proposals, examples, and background material.
6. Preserve expressly locked wording only when no governing register threshold requires rewriting it, or when the user expressly locks it against register elevation.
7. Preserve numbering, lettering, headings, indentation, and hierarchy unless the user authorizes restructuring.
8. Identify missing facts that would materially change legal effect, and ask in chat only when they cannot be resolved from authorized sources.

## 2. Set the authority register

Read [the register guide](references/register-guide.md).

1. Treat any user-specified register threshold as governing for both new and existing documents.
2. If any text in a new or existing document fails to meet the governing threshold, do not excuse it as user text and do not apply minor cosmetic patches; perform a full rewrite of the offending text to reach the threshold.
3. If an existing document already meets or exceeds the user's requested threshold (for example, the user requests Sovereign for a new clause in an Archaic document), match the existing document's higher register rather than dropping down.
4. State a material register mismatch before changing it.
5. Use the instrument class (AGENTS.md §9.2) and instrument type to select an authority register and modal set when no text or tier is supplied:
   1. Legislative instruments (constitution, charter, by-law, standing orders, resolution, administrative order): Formal, Sovereign, or Archaic register using `shall`.
   2. Prescriptive instruments (policy, code, framework, standard, procedure, SOP, manual, protocol, guideline): Standard or Formal register using `must` for obligations and `will` for scope, application, and declared legal effects.
   3. Declaratory instruments (circular, advisory, notice, certificate, determination, minutes, correspondence): Standard or Formal register without command modals.
   4. Procedure, SOP, manual, and protocol steps: imperative mood, opening with the responsible position.
6. Use Standard for accessible policies, notices, terms, and simple agreements.
7. Use Formal for institutional resolutions, deeds, and administrative agreements below contract threshold.
8. Use Sovereign as the starting floor for contracts, charters, treaties, and foundational instruments.
9. Use Archaic for constitutions and when the user requests historical reconstruction.
10. Default to Sovereign when no other rule resolves the register.
11. Treat the selected register as a floor. Do not remove valid higher-register clauses solely to reduce register.

## 3. Control the sources

1. Read every controlling source per `AGENTS.md` §3 before drafting (in full for `<= 250` lines or whole-document tasks; or outline + Definitions/Scope + relevant articles with cross-referenced dependencies up to 3 levels deep for `> 250`-line targeted edits).
2. Verify current law when legal validity or compliance depends on it.
3. Introduce each party or short name once at the first logical place using `hereinafter` (e.g., `The Kestrel Community Initiative (hereinafter "KCI")` or `hereinafter "the Client"`), and state every definition using `is` (`A **Person** is...`, `A **court of competent jurisdiction** is...`), never `means`.
4. Enforce tense and modal register: use `shall`/`shall not`/`may` (legislative) or `will`/`must`/`must not`/`may` (prescriptive) for operative obligations, prohibitions, and permissions; never use bare present reporting tense for operative rules (e.g., `"The Form collects..."`). Reserve simple present strictly for stating an existing physical or logical state of law (`"The requirements of article 9, as written, are not mandatory"`) or a present performative judicial order (`"The court hereby orders..."`).
5. Replace mechanical `"the following"` and `"as follows"` chapeaux with integrated syntactic chapeaux (for example, `"The Form may collect"` or `"A person may enforce article 9 where"` followed by a U+2014 em dash). U+2014 em dashes are permitted when introducing a list/chapeau per `AGENTS.md` §9.10.
6. Understand that legal instruments are both flairy (carrying the rhetorical cadence of their register) and functional (legally operative and unambiguous).
5. Never guess register cadence; read [the register guide](references/register-guide.md), [register examples](examples/goldilocks-spectrum.md), and [historical sources](references/historical-sources.md), and search the web when needed to verify expected cadence and primary sources.
6. Do not copy source language beyond the user's authorization or applicable quotation limits.
7. Record the source for each proposition that depends on external law.
8. Keep source text, interpretation, and proposed language distinct.

## 4. Model the instrument

1. Identify the instrument's legal rank: supreme, master, or subordinate.
2. Identify each actor, capacity, power, duty, right, prohibition, trigger, procedure, exception, consequence, remedy, and review path.
3. Identify defined terms and settled legal classes.
4. Replace repeated instance lists with a defined class when the class is legally coherent.
5. Map every internal cross-reference.
6. Map every dependency on another instrument.
7. Identify the legal effect of amendment, repeal, conflict, invalidity, severance, termination, and survival.
8. Identify the specific evasions or hostile readings the instrument must foreclose.

## 5. Apply the nine doctrines

### Doctrine 1: Register floor

1. Draft at or above the selected register.
2. Keep the text comprehensible to the intended reader.
3. Remove language that falls below the selected register.
4. Preserve valid elevated provisions unless the user authorizes their removal.

### Doctrine 2: Functional enumeration

1. Assign an independent legal vector to every item in a series.
2. Remove items that share the same vector.
3. Retain separate terms for separate legal domains.
4. Define a settled class when three or more examples express one coherent category.
5. Use each finality phrase at most once in the instrument.
6. Select finality language from [the termination phrase asset](assets/termination-phrases.md).

### Doctrine 3: Singularity of thought

1. Give each operative unit one primary command, permission, prohibition, trigger, or consequence.
2. Split independent commands into separate paragraphs.
3. Put intent, history, and motivation in recitals or a preamble.
4. Keep justification and drafting commentary out of operative provisions.

### Doctrine 4: Sovereign granting

1. State obligations as commands.
2. State permissions and rights as grants.
3. Do not make the instrument beg, hope, encourage, or request compliance.
4. Select the modal by instrument class as defined in AGENTS.md §9.2:
   1. Legislative instruments: `shall` for obligations and declared effects.
   2. Prescriptive instruments: `will` for declared effects; `must` for obligations.
   3. Declaratory instruments: no command modals.
   4. Procedure steps: imperative mood.
5. Use `shall` for Formal, Sovereign, and Archaic obligations when the instrument is legislative.
6. Use `may` for permissions.
7. Never leave a legal effect in the bare present tense in a legislative or prescriptive instrument.
8. Never assign a duty to a thing, document, agreement, system, or passive subject. Name the responsible position.

### Doctrine 5: Supremacy and subordination

1. Give a supreme instrument global priority within its lawful field.
2. Give a master instrument domain-specific priority.
3. Make a subordinate instrument acknowledge the controlling instrument.
4. State the conflict trigger, affected scope, consequence, and survival rule.
5. Do not claim supremacy beyond the instrument's lawful authority.

### Doctrine 6: Closed ecosystem

1. Use every defined term consistently.
2. Use exact cross-references.
3. Do not paraphrase an established definition, prohibition, power, remedy, or penalty.
4. Resolve inconsistent terminology before delivery.

### Doctrine 7: Application severability

1. Use ordinary severability for prescriptive instruments (with `will` for declared effects per AGENTS.md §9.2).
2. Preserve unaffected provisions when severance is legally possible.
3. Use sovereign-core protection (with `shall`) for supreme governing instruments when severance would defeat the instrument's essential intent.
4. Distinguish partial invalidity, total invalidity, prospective effect, and retroactive effect.

### Doctrine 8: Sentinel audit

Inspect [gap and authority scenarios](examples/gap-and-authority-scenarios.md) for illustrative (non-exhaustive) role and gap patterns.

1. Match gap analysis to the user's authority:
   - When the user is a drafter or authority with power to write or amend, actively hunt for legal gaps, loopholes, evasion vectors, and standing or dismissal risks, and propose concrete fixes.
   - When the user is a subordinate or recipient without modification authority, advise on compliance, illegal or unenforceable provisions, and operational or legal concerns; never advise a subordinate on exploiting loopholes to violate an instrument.
2. Test each substantive clause against at least one plausible hostile reading, including evasion through agents, intermediaries, alternative instruments, procedural bypass, and conflicting authority.
3. Close each verified loophole within the authorized scope, and advise the user on avoiding gaps that could cause loss of standing.
4. Report every caught gap and unresolved legal conflict in chat (never as a two-sentence summary), stating: (1) what was caught, (2) the problem it causes, (3) what it would lead to, and (4) the proposed solution.
5. Do not present an unresolved legal conclusion as settled.

### Doctrine 9: Structural fidelity

1. Preserve the user's structure.
2. Preserve user-supplied wording only when it meets or exceeds the governing threshold or is expressly locked against register change; otherwise rewrite offending below-threshold text in full.
3. Propose necessary structural or substantive changes before applying them.
4. Apply approved changes only.
5. Elevate unlocked text without changing its legal effect unless the task requires a substantive change.

## 6. Draft the instrument

1. Draft definitions before provisions that depend on them.
2. State every definition as "A **Term** is ...", never "means". Adopt a term already defined in a controlling instrument by reference, without redefining it.
3. Draft powers, rights, duties, and prohibitions before procedures and remedies.
4. Draft triggers before consequences.
5. Draft exceptions immediately after the rule they qualify.
6. Draft conflict, amendment, severability, survival, commencement, and execution provisions in the instrument's required order.
7. Use direct role-attributed commands.
8. Use the fewest words that preserve legal effect.
9. Remove redundant flourish, synonym stacks, generic recitals, and duplicated safeguards.
10. Separate deliverables from chat: forcibly trim user chat explanations, strategic rationale, future plans, chat-style warnings, compliance-gap admissions, and user-blaming statements out of the instrument, and raise all concerns in chat.
11. Never offer unrequested details or insert sensitive particulars (IDs, certificates, contacts, auditors, financial details) merely because they are known; obtain explicit user consent before inserting any sensitive item even when requested.
12. Keep titles human-readable. Do not expose internal file paths or production notes.

## 7. Verify the draft

Read [the post-drafting checklist](references/post-drafting-checklist.md).

1. Compare the final text with the user's instructions and controlling sources.
2. Verify every defined term and cross-reference.
3. Verify every number, date, threshold, office, party, and jurisdiction.
4. Verify enumeration and hierarchy against the source text.
5. Verify modal verbs and register consistency.
6. Verify each series for independent legal vectors.
7. Verify finality phrase distribution.
8. Verify severability and supremacy against the instrument's rank.
9. Perform the hostile-reading audit.
10. Read the complete final instrument from start to finish.
11. Provide a concise evidence table when the user requests an audit.
12. Do not reveal private chain-of-thought or hidden reasoning.

## 8. Produce fixed-page instruments

1. Use the applicable DOCX or PDF skill.
2. Read [letterhead and pagination](../documentation/references/letterhead-and-pagination.md).
3. Regenerate every derived artifact after a source change.
4. Render the exact final artifact.
5. Inspect every page.
6. Verify page flow, headings, tables, images, cross-references, headers, footers, folios, signature blocks, and execution pages.
7. Deliver only the final verified artifact.

## 9. Pre-completion checklist

Before delivering any legal instrument, confirm evidence exists for each item:

- [ ] New vs. existing document and user modification authority determined first.
- [ ] Controlling sources and existing text read manually in full from start to finish.
- [ ] Authority register threshold enforced (below-threshold text rewritten in full; higher existing register preserved; constitutions Archaic; contracts starting at Sovereign).
- [ ] Cadence verified from references, examples, and web search when needed (both flairy and functional, never guessed).
- [ ] Rationale and intent restricted to recitals or preamble; operative provisions contain direct commands only.
- [ ] No synonym stacking; every enumerated item possesses an independent legal vector.
- [ ] Closed ecosystem: every defined term used consistently; cross-references resolve.
- [ ] Sentinel audit: role-aware gap analysis completed and reported in chat with what was caught, problem, consequence, and proposed solution.
- [ ] Supremacy, subordination, and severability explicitly defined.
- [ ] Deliverable separated from chat: no user chat context, unconsented sensitive data, embedded warnings, AI attribution, or internal status labels.
- [ ] No U+2014 em dashes in normal prose.
- [ ] Final instrument read manually in full from start to finish.

