# Implementation Plan: Integrated Legal Chapeaux and Em Dashes

## 1. Proposed Changes (Held Pending User Go-Ahead)

1. **`legalese/SKILL.md` & `legalese/references/register-guide.md` `[MODIFY]`**: Prohibit mechanical `"the following"` / `"as follows"` chapeaux; require integrated syntactic chapeaux (`...may collect—`, `...where—`, `...provided that—`) and note that U+2014 em dashes are permitted for list-introducing chapeaux per `AGENTS.md` §9.10.
2. **`documentation/SKILL.md` `[MODIFY]`**: Reinforce integrated chapeaux over `"the following"` / `"as follows"` in structured policies, SOPs, and instruments.

## 2. Verification Plan

- Run `./tools/validate-all.sh` and `steward.py check`.
