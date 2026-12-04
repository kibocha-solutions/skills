# Implementation Plan

## Proposed Changes

1. `[MODIFY]` `/mnt/data/workspace/skills/AGENTS.md`
   - Section 8: Strengthen sensitive-data gate (no unrequested info, no inserting data merely because it is known, explicit user consent required for any sensitive item).
   - Section 9: Define deliverables (anything copyable, downloadable, savable, or distributable), mandate forcible trimming of user chat explanations and strategic rationale, and prohibit embedding chat-style warnings, compliance-gap reports, self-undermining admissions, or user-blaming statements inside deliverables.
   - Section 12: Require zero-context conversational user communication backed by primary evidence, tailored to a reader who has not read the code or text, with no meta-announcements.
   - Section 14: Add deliverable-vs-chat separation and sensitive-data consent verification checks.
   - Verify total word count remains strictly under 2,500 words (`wc -w AGENTS.md`).

2. `[MODIFY]` `/mnt/data/workspace/skills/human-writer/SKILL.md`
   - Add deliverable-vs-chat separation, forcible trimming of user explanations/context, prohibition on embedded warnings/admissions/user-blame, and sensitive-data consent checks across Sections 1, 3, 4, and 5.

3. `[MODIFY]` `/mnt/data/workspace/skills/legalese/SKILL.md`
   - Section 1: Determine new vs. existing document first; assess user role and modification authority.
   - Section 2: Set constitutions to Archaic and contracts to start at Sovereign; enforce threshold governance (full rewrite of offending below-threshold text; match any higher register already present in an existing document).
   - Section 3: Require flairy-and-functional cadence verification via register guide, examples, historical sources, and web search (no guessing).
   - Section 5 & 6: Enforce role-aware gap analysis (compliance/illegality for subordinates without modification authority; loophole/standing-gap closure for drafters with authority), four-part gap reporting in chat, deliverable-vs-chat separation, and sensitive-data consent. Link `examples/gap-and-authority-scenarios.md`.

4. `[MODIFY]` `/mnt/data/workspace/skills/legalese/references/register-guide.md`
   - Align register defaults (constitutions = Archaic, contracts start at Sovereign), threshold rewrite rule, higher-register preservation, and flairy-and-functional cadence verification.

5. `[MODIFY]` `/mnt/data/workspace/skills/legalese/references/post-drafting-checklist.md`
   - Add checks for threshold full-rewrite compliance, role-aware gap analysis, four-part chat reporting, deliverable-vs-chat separation, and sensitive-data consent.

6. `[NEW]` `/mnt/data/workspace/skills/legalese/examples/gap-and-authority-scenarios.md`
   - Illustrative, non-exhaustive scenarios (explicitly marked as illustrative, not closed grounds): contractor two-day/scope/availability dismissal trap, intern receiving a CEO policy, and Archaic constitution drafting without context leakage.

7. `[MODIFY]` `/mnt/data/workspace/skills/legalese/evals/evals.json`
   - Add objective evaluation cases for threshold full-rewrite, higher-register preservation, role-aware gap reporting, and deliverable-vs-chat separation.

## Verification

- Re-read all modified/created files in full from disk.
- Check `wc -w AGENTS.md` (< 2,500) and `wc -l` on `SKILL.md` files (< 500).
- Check for U+2014 em dashes and AI attribution.
- Run `python3 steward/scripts/steward.py check` and `graphify update .`.
- Commit and push per `ci-cd/SKILL.md`.
- Run `bootstrap/scripts/ensure-*-link.sh` and `enforce-*-rules.sh` for installed hosts and verify alignment.
