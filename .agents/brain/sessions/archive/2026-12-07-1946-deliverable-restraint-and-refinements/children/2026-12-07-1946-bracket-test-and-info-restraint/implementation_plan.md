# Implementation Plan: Bracket-Necessity Test and Conservative Information Sharing

## 1. Proposed Changes (Held Pending User Go-Ahead)

1. **`human-writer/SKILL.md` `[MODIFY]`**: Add the bracket-necessity test under `## 3. Revise` and `## 5. Pre-completion checklist`; strengthen §3.12–3.13 to enforce default recoil on information sharing (express user approval or unambiguous express form request only, plus scam-risk confirmation for sensitive items) and ban morality-policing / unsolicited attachment-echoing admissions or boasts.
2. **`human-writer/references/weak-ai-writing-patterns.md` `[MODIFY]`**: Add parenthetical context-leaking brackets and unsolicited "transparency" / boasting clauses as named weak AI patterns to eliminate.
3. **`documentation/references/ngo-and-donor-narrative.md` `[MODIFY]`**: Prohibit echoing uploaded supporting-document details (incorporation dates, auditor license numbers, unrelated grant figures) or disqualifying admissions in proposal narrative unless unambiguously and expressly requested by the form prompt.
4. **`AGENTS.md` `[MODIFY]`**: Tighten §8.2 / §9.5 if needed to reflect the unambiguous-express-request + scam-risk confirmation rule while staying `< 2,500` words.

## 2. Verification Plan

- Run `wc -w AGENTS.md` (`< 2,500`), `./tools/validate-all.sh`, and `steward.py check`.
