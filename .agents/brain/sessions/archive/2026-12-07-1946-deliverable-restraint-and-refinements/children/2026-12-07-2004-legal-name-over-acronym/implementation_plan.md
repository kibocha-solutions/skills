# Implementation Plan: Default to Full Legal Name Without Unrequested Acronyms

## 1. Proposed Changes (Held Pending User Go-Ahead)

1. **`human-writer/SKILL.md` `[MODIFY]`**: Add the full-legal-name-by-default rule (no parenthetical acronyms unless a separate acronym field exists or the form expressly asks for `Legal name (including acronym)`).
2. **`documentation/references/ngo-and-donor-narrative.md` `[MODIFY]`**: Require full legal name without parenthetical acronyms by default across donor forms and proposals, using a fictional example (`Kestrel Community Initiative`, not `Kestrel Community Initiative (KCI)`).

## 2. Verification Plan

- Run `./tools/validate-all.sh` and `steward.py check`.
