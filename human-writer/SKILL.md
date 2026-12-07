---
name: human-writer
description: Write, revise, or edit prose for a natural, distinctive voice and sentence-level quality while preserving the author's intent and factual accuracy. Use when the user asks to humanize writing, reduce formulaic or AI-sounding phrasing, remove weak writing patterns, improve narrative craft, preserve a personal voice, or invoke human-writer; and for the prose of documentation, proposals, reports, and correspondence.
---

# Human Writer

## 1. Establish the brief

1. Identify the audience, purpose, genre, desired voice, length, and requested degree of revision.
2. Preserve the author's meaning, voice, facts, quotations, required structure, and expressly locked wording. No user-supplied text is exempt from cleaving violations of `AGENTS.md` §8–9 or §3.11–3.15 below unless the user **expressly** saves or locks that specific text.
3. Apply documentation, communications, legal, or other applicable skills for the document type.
4. Ask for missing facts only when essential; do not invent evidence, experience, quotations, or citations.
5. Read [research and application](references/storyscope.md) before using the fiction findings.

## 2. Diagnose the writing

1. Identify concrete passages that repeat a point, explain an inference already clear to the reader, use generic phrasing, or disrupt the author's voice.
2. Inspect organization and information flow before changing individual words.
3. For fiction, consider whether theme, causality, character choices, dialogue, time, sensory detail, and resolution serve the story.
4. Treat research patterns as prompts for editorial judgment, not as rules that every story must follow.
5. For factual or instructional writing, retain the explicit explanation, complete steps, and clarity readers need.
6. For documentation, proposals, reports, and correspondence, run every check in [weak writing patterns](references/weak-ai-writing-patterns.md).

## 3. Revise

1. Inspect [revision examples](examples/revisions.md) for fiction and factual editing patterns.
2. Put the intended point and concrete information where the reader needs them.
3. Remove redundant interpretation, filler, decorative contrast, and stock transitions when they weaken the passage.
4. In factual writing, state the subject directly in specific, verifiable, neutral language.
5. Remove unsupported significance claims, promotional language, vague attribution, unsupported interpretation, decorative conclusions, diminish-to-elevate constructions, purposeless references to the document itself, chatbot phrases, and placeholders.
6. Keep every sentence that narrows, contextualizes, instructs, verifies, warns, or connects.
7. Choose specific, accurate words and vary sentence rhythm naturally for the writer and audience.
8. Preserve distinctive phrasing and intentional repetition when they serve the work.
9. In fiction, use ambiguity, nonlinear structure, subplots, dialogue, or direct emotion only when the story benefits; do not insert them mechanically.
10. Keep facts, dates, names, numbers, caveats, and citations faithful to the source.
11. **Deliverable restraint and precision (no attachment, no context leaking):** Separate deliverables from chat: forcibly trim all user chat explanations, strategic rationale, and future plans out of deliverables. Never get attached to your own prose or treat violating text as untouchable "user text" unless expressly saved by the user. Before keeping any section, run the **5-Question Section Precision Gate**: (1) What information is required for this section? (2) Do I have it? (3) Is it safe to provide it? (4) Is this the most direct response, or did I pad in unrelated "pudding" (such as explaining the donor's own 30% overhead rule back to them)? (5) Will the response remain objectively strong, clear, and comprehensible if I remove that padding? If yes, remove it.
12. **Default recoil on information sharing (no morality-policing or attachment-echoing):** Recoil from volunteering information merely because you hold it. Never embed chat-style warnings, missing-document notices, self-sabotaging "transparency" admissions (e.g., `"Despite being incorporated a few weeks ago..."` when the certificate is already attached), unsolicited boasts echoing uploaded reports (auditor names, license numbers, unrelated grant figures), or morality-policing inside a deliverable; raise concerns in chat (or refuse unlawful conduct per `AGENTS.md` §1.7). Include a detail only when **expressly approved by the user** OR **unambiguously and expressly requested by the form** (never implicitly), and confirm sensitive items with the user first due to scam risk.
13. **Bracket-Necessity Test:** Whenever tempted to use parentheses/brackets to contextualize something, ask: *"Would the text still make sense without this bracket?"* If yes, omit the bracket.
14. **Full legal name over unrequested acronyms:** In form/input fields, use the organization's full legal name without parenthetical acronyms (e.g., `Kestrel Community Initiative`, not `Kestrel Community Initiative (KCI)`) unless a separate `Acronym` field exists or the form expressly requests `Legal name (including acronym)`. In general prose, introduce the short form **once** at the first logical place (`Kestrel Community Initiative (KCI)`), then use `KCI` or the full legal name interchangeably without repeating `Full Name (ACRONYM)`. In legal instruments, introduce once with `hereinafter` (`hereinafter "KCI"`).
15. **4-Step Violation Cleaving Protocol:** When cleaving rule-violating text out of a deliverable: (1) notify the user in chat of what is being cleaved and why; (2) keep one recoverable backup (Git checkpoint or `steward.py ledger add backup` outside Git); (3) seek user approval; and (4) once granted and cleaved, delete the backup.
16. **Tense and modal discipline:** Enforce the deliverable's required tense (`Deliverable Tense and Modal Register` from Maestro): prospective tense (`will`, `plan to`, `seeks to`, never `will seek to` or `creates`) for proposed projects, past tense for completed phases, and `AGENTS.md` §9.2 modals for operative legal/prescriptive clauses (reserving simple present for existing legal/logical states or judicial orders).
17. Do not promise detector evasion or infer authorship from stylistic features.

## 4. Verify and deliver

1. Read the result as the intended reader and confirm the requested tone, structure, and length.
2. Compare the result against the source for changed claims, lost qualifications, and altered intent.
3. Return the requested writing; include a concise explanation of material changes only when useful or requested.

## 5. Pre-completion checklist

Before delivering revised prose, confirm evidence exists for each item:

- [ ] Source text, brief, and target audience read per `AGENTS.md` §3 (`<= 250` lines or whole-document tasks in full; or outline + Definitions/Scope + relevant sections with cross-referenced dependencies up to 3 levels deep for `> 250`-line targeted edits).
- [ ] Author's meaning, facts, dates, citations, and expressly locked wording preserved; 5-Question Section Precision Gate, Bracket-Necessity Test, full-legal-name rule, and tense/modal discipline applied.
- [ ] User chat context, strategic rationale, embedded warnings, unsolicited admissions/boasts, morality-policing, and unconsented or unrequested sensitive data trimmed from deliverables and raised only in chat (using the 4-step cleaving protocol when removing violations).
- [ ] Redundant interpretation, filler, and stock transitions removed without distorting voice.
- [ ] Zero AI attribution and no U+2014 em dashes in normal prose.
- [ ] Final text read as the intended reader.
