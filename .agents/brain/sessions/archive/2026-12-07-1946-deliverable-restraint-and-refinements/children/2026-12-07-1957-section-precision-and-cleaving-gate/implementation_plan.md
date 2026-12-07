# Implementation Plan: Section Precision Gate, Anti-Condescension, and Violation Cleaving Protocol

## 1. Proposed Changes (Held Pending User Go-Ahead)

1. **`human-writer/SKILL.md` `[MODIFY]`**:
   - Add the 5-question Section Precision Gate and anti-condescension rule (never explain the donor's own rules back to them).
   - Update §1.2 / §3 so user-supplied text is NOT exempt from cleaving violations unless expressly saved/locked by the user, and add the 4-step Steward-compliant cleaving protocol (notify -> backup -> seek approval -> cleave & delete backup).
   - Align §5 checklist item 1 with `AGENTS.md` §3 (dependency-bundled section reading up to 3 levels deep for >250-line documents).
2. **`documentation/SKILL.md` & `documentation/references/ngo-and-donor-narrative.md` `[MODIFY]`**:
   - Add the 5-question Section Precision Gate and ban restating the donor's own limits/rules back to them.
   - Align `doc-coauthoring/SKILL.md` checklist item with `AGENTS.md` §3.
3. **`steward/SKILL.md` `[MODIFY]`**:
   - Note under §3 (Recovery mechanism) that when cleaving rule-violating text from a deliverable, the agent notifies the user, holds one recoverable backup (Git or `steward.py ledger add backup`), seeks approval, and deletes the backup once granted and cleaved.
