# Goal: Section Precision Gate, Anti-Condescension, and Violation Cleaving Protocol

## 1. User Intent and Verbatim Instructions

Parent goal: [../../goal.md](../../goal.md).

The user added the following requirements (still held in `PLANNING`, do not implement yet):
- **No "Explain Like I'm 9" in Deliverables:** Explaining like a 9-year-old belongs in chat for the user, never in deliverables for high-level audiences (e.g., grant donors who wrote the rules themselves). Never write `"In compliance with the 30% overhead limit, we restricted..."` to a donor who already set that limit.
- **Precision Over Conciseness (5-Question Section Gate):** Agents must stay **precise** (not merely concise) by asking for every section:
  1. What information is required for this section?
  2. Do I have this information?
  3. Is it safe to provide it?
  4. Is what I am providing the most direct response to the section information request, or did I pad in unrequested, unrelated pudding?
  5. Will the response remain objectively strong, clear, and comprehensible when I remove that padding?
- **Cross-Deliverable Section Definition Confirmation:** Confirm that `AGENTS.md` §3's dependency-bundled section definition (point of interest + Definitions/Scope + cross-referenced dependencies up to 3 levels deep) applies across all non-code deliverables, and align `human-writer/SKILL.md` / `doc-coauthoring/SKILL.md` checklists if any still say "in full" unconditionally.
- **No Attachment to Agent or User Text on Violations (+ Steward Cleaving):** Prohibit agents from getting attached to their own prose or treating violating text as protected "user work." No text provided by the user is protected as "user text" when it comes to violations of this order unless the user **expressly** saves/locks it. When cleaving out violations of this order:
  1. Notify the user in chat.
  2. Keep a recoverable backup (Git/checkpoint in Git, or single `steward.py` tracked backup outside Git).
  3. Seek user approval.
  4. Once granted and cleaved, delete the backup (and close any steward ledger entry).

## 2. Falsifiable Success Criteria

- [ ] SC-1: `human-writer/SKILL.md`, `documentation/SKILL.md`, and `documentation/references/ngo-and-donor-narrative.md` embed the 5-question Section Precision Gate and prohibit donor/expert condescension (no "explain like a 9-year-old" or restating the donor's own rules back to them).
- [ ] SC-2: `human-writer/SKILL.md` and `documentation/SKILL.md` state that user-supplied text is not exempt from cleaving rule violations unless expressly saved/locked by the user, and enforce the 4-step Steward-compliant cleaving protocol (notify -> recoverable backup -> seek approval -> cleave & delete backup).
- [ ] SC-3: `human-writer/SKILL.md` §5 and `doc-coauthoring/SKILL.md` reference `AGENTS.md` §3 for dependency-bundled section reading on >250-line documents so no skill contradicts `AGENTS.md` §3.
