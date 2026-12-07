# Goal: Replace Mechanical "the following" / "as follows" Chapeaux with Integrated Legal Chapeaux and Em Dashes

## 1. User Intent and Verbatim Instructions

Parent goal: [../../goal.md](../../goal.md).

The user identified a recurring defect in legal and prescriptive drafting (shown in [../2026-12-07-2017-deliverable-tense-enforcement/evidence/present-tense-bug-example.png](../2026-12-07-2017-deliverable-tense-enforcement/evidence/present-tense-bug-example.png), clause `2.2: "The Form may collect the following classes of personal data:"`):
- Agents mechanically insert `"the following"` or `"as follows"` on every chapeau instead of using clean, integrated legal syntax.
- **Required Standard:**
  - Avoid mechanical `"the following"` and `"as follows"` in chapeaux.
  - Use direct, integrated legal chapeaux that flow syntactically into the enumerated clauses (e.g., `"The Form may collect—"` / `"A person may enforce article 9 where—"` / `"Subject to paragraph (2), the Authority may—"`).
  - Em dashes (`—`) are explicitly permitted on list-introducing chapeaux (consistent with `AGENTS.md` §9.10: *"Do not use U+2014 em dashes in normal prose, except when introducing a list."*).

## 2. Falsifiable Success Criteria

- [ ] SC-1: `legalese/SKILL.md` and `documentation/SKILL.md` (plus `tools/validate-all.sh` if it checks em dashes) explicitly permit U+2014 em dashes when introducing a list/chapeau and prohibit mechanical `"the following"` / `"as follows"` chapeaux when an integrated chapeau works.
