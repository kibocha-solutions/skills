# Walkthrough

## Phase 1: Session Setup
- Created active Maestro session `2026-12-04-1938-legalese-agents-deliverable-rules` following user approval of the implementation plan.

## Phase 2: Global Rules and Human Writer
- Updated `AGENTS.md` (Sections 8, 9, 12, 14) to enforce deliverable-vs-chat separation, forcible context trimming, explicit consent for sensitive data, and zero-context conversational user communication. Verified word count: 2,493 words (< 2,500).
- Updated `human-writer/SKILL.md` (57 lines) with deliverable-vs-chat separation, context trimming, and sensitive-data consent.

## Phase 3: Legalese Skill, References, Examples, and Evals
- Updated `legalese/SKILL.md` (201 lines), `references/register-guide.md`, and `references/post-drafting-checklist.md` for new-vs-existing detection, threshold full-rewrite vs. higher-register preservation, Archaic constitutions, Sovereign-floor contracts, flairy-and-functional cadence verification (including web search), role-aware gap analysis, four-part chat reporting, and deliverable-vs-chat separation.
- Created `legalese/examples/gap-and-authority-scenarios.md` with illustrative, non-exhaustive scenarios.
- Updated `legalese/evals/evals.json` with 4 objective evaluation cases.

## Phase 4: Verification
- Re-read all modified/created files in full from disk.
- Verified `evals.json` syntax, zero U+2014 em dashes, `steward check: clean`, and `graphify update .`.
