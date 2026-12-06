# Goal: Enforce Illustrated Reporting, Unconditional No-Summary Rule, Evidence Reliance, and Batch Execution

## 1. User Intent and Verbatim Instructions

The user requested the following refinements affecting `AGENTS.md`, `maestro`, and `coordinator`:

1. **Illustrated Explanations and Confirmation of Comprehension:** When the user requests a complex feature or change, a change with moving parts, or asks for confirmation of comprehension, the agent must explain in detail while including illustrations—such as annotated UI screenshots showing the expected result (modeled on [annotated-table-example.jpg](evidence/annotated-table-example.jpg) and [annotated-form-example.jpg](evidence/annotated-form-example.jpg))—so the user gets what they see. Once approved (with or without corrections), the approved annotated illustration must be saved into the Maestro session (`evidence/`) so executing and auditing agents can check output against that exact standard.
2. **Mandatory Reliance on Session Evidence:** Maestro rules must require parent and child sessions (and executing/auditing agents) to actively inspect and rely on embedded images, annotated screenshots, code snippets, and excerpts—never ignore or skim them.
3. **Unconditional Prohibition on Summaries:** Summaries are prohibited when making Maestro sessions and in chat reporting. Instruct agents explicitly that this prohibition on summaries is never balanced against other instructions (such as conciseness or token-saving); if any conflict or inconsistency exists, the prohibition on summaries in Maestro sessions and chat prevails.
4. **Snippet and Illustration Threshold:** Define a clear threshold for when to include snippets/illustrations in chat and sessions versus when not to:
   - Include snippets and annotated screenshots for UI, layout, frontend components, targeted code fixes, or key structural parts (e.g., heading titles of a long document) where visual/code specificity prevents the user from repeating themselves.
   - Do NOT include full-body snippets when the snippet would effectively be writing the deliverable itself (e.g., writing a 10-page essay in chat as a snippet); provide detailed explanations, plans, and targeted structural snippets (such as heading titles) instead.
5. **Parallel Batch Execution Before Verification (All Deliverables):** When a parent session has multiple children (e.g., 30 changes) and work is approved:
   - First, confirm the problem and intended approach are specified in Maestro (stop and focus on problem specification if missing, unless the change is minimal or actively being planned/discussed).
   - Second, execute implementation fixes across all children in batch/parallel without deviating to run backend tests, DB tests, unrelated bug fixes, or per-child visual verification after each child. Separate each child's tasks into implementation tasks and audit/verification tasks so workers check off implementation tasks and skip testing during the implementation pass.
   - Third, once all children are implemented, run the applicable verification/audit suite in batch across all deliverables and apply targeted fixes where gaps exist.

## 2. Problem Definition and Primary Evidence

1. **Annotated Reporting Examples:** The user provided two reference screenshots ([evidence/annotated-table-example.jpg](evidence/annotated-table-example.jpg) and [evidence/annotated-form-example.jpg](evidence/annotated-form-example.jpg)) demonstrating how to present a rule change alongside annotated live UI screenshots (`277 px` / `250 px` / `256 px` column-width annotations and highlighted form layout reorganization) in chat before saving the approved standard to the Maestro session.
2. **Sequential Loop Bottleneck:** Without an explicit batch-implement-then-batch-verify rule, agents executing multi-child sessions run full test suites or visual browser checks after every single child, turning 30 small fixes into days of serial test loops.
3. **Word Budget Constraint (`R-001`):** `AGENTS.md` is currently `2,493` words against the `< 2,500` word cap in `R-001` and `tools/validate-all.sh`, requiring concise tightening of redundant wording elsewhere in `AGENTS.md` when adding the new mandates.

## 3. Non-Negotiable Constraints and Required Skills

- Required skills: `maestro`, `coordinator`, `steward`, `documentation`, `graphify`.
- Repository `approval_mode`: `ask`.
- Ruling `R-001`: `AGENTS.md` must remain strictly `< 2,500` words, preserve §§3-11 numbering, and contain zero U+2014 em dashes.

## 4. Falsifiable Success Criteria

- [ ] SC-1: `AGENTS.md` enforces the unconditional no-summary rule (prevailing over any conflicting rule), illustrated comprehension/reporting with the snippet threshold, mandatory evidence reliance, and batch-implement-then-batch-verify across all deliverables while remaining `< 2,500` words.
- [ ] SC-2: `maestro/SKILL.md`, `maestro/references/goal-protocol.md`, `maestro/references/session-lifecycle.md`, and `maestro/examples/illustrated-reporting-and-batch-execution.md` document all five requirements with the two annotated UI screenshot examples in `maestro/examples/assets/`.
- [ ] SC-3: `coordinator/SKILL.md` enforces the Problem Specification Gate, parallel batch implementation (implementation tasks only), consolidated verification + targeted fixes, and mandatory evidence reliance.
- [ ] SC-4: `./tools/validate-all.sh`, `steward.py check`, and `graphify update .` pass with zero findings.
