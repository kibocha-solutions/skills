# Goal: Create `hurricane` Brainstorming & Deep Web-Research Skill

## 1. User Intent and Verbatim Instructions

Parent goal: [../../goal.md](../../goal.md).

The user requested designing a new brainstorming and deep web-research skill (proposed name: `hurricane`) built on:
1. **3-Stage Brainstorming Funnel (Chain-of-Thought + Research):**
   - **Stage 1 (100 Researched Ideas):** Research reputable **successful and failed** ideas/models first, then produce **100** good ideas as short titles ordered by preference and strength.
   - **Stage 2 (Edge-Case Interrogation, Sibling Synergy, Context-Calibrated Boldness, and Filter to ~50 + Filtered-Out Log):** Revisit the list with deeper research—not to be "bold for the sake of it," but to strengthen and ground ideas by:
     - **Sibling / Source-Synergy Mapping:** Identify sibling ideas that share the same underlying source, infrastructure, or supply chain (like cooking oil, soap, lotion, and petroleum jelly from one refinery/feedstock) so they reinforce, contextualize, and ground each other.
     - **Hard Edge-Case & Overlooked-Gap Questions:** Ask the hard, precise, narrow questions other organizations miss or shy away from (e.g., in a women's empowerment program: migrant women, disabled women, or women with chronic illnesses) and run rigorous research on those exact edge cases.
     - **Context-Calibrated Risk & Budget Judgment:** Let research govern how bold, how niche, and how budget-viable each idea is—averting **donor risk** in non-profit/grant contexts and **financial/market risk** in for-profit/investor contexts.
     - Deduplicate overlaps so no two ideas are alike, and filter down to **~50** strong ideas while keeping a separate **filtered-out log** recording each dropped idea and why it was cut.
   - **Stage 3 (Deep Research & Up to 20 Strong Pitches):** Conduct deeper primary-source verification on the top candidates, explicitly answering **who we serve** (beneficiaries for non-profits; clients/customers for for-profits), **budgeting/financial capacity**, **timeline**, **markets**, **global/local risks**, **successful + failed precedents**, and **replicability**, then write a strong, full-depth pitch for up to **20** ideas following `AGENTS.md` §12 response standards (never terse summaries).
2. **Strict Web-Research Standard (from `Sanofi Grant Application Review`, conversation `0f02490b-6171-41e9-93fe-d66d21eafe39`, step 90):**
   - Verbatim instruction: *"do manual personal verification of new sources ... we will also look at whether we have models by other ngos etc, we ill look at whether it can be reliably replicated and whether we can prove it. we need this as cold hard documents not a simple web tool call, an actual web navigation and document download or copy. Then we read the evidence, and make the best case we can"*
   - Require agents conducting web research to obtain the **freshest, most stable, strongest, and most viable** primary materials (actual browser navigation, primary PDFs/official documents downloaded/verified, failure-mode and replicability checks, never relying solely on bare `search_web` snippets).

## 2. Falsifiable Success Criteria

- [ ] SC-1: New skill `hurricane/SKILL.md` (with `references/` and `examples/`) created per `skill-creator` standards, implementing the 3-stage funnel (100 -> ~50 + filtered-out log -> up to 20 full pitches) and strict primary-source web-research standards.
- [ ] SC-2: `./tools/validate-all.sh` passes all skills including `hurricane`, and `steward.py check` is clean.
