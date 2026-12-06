# Illustrated Reporting and Batch Execution Examples

## 1. Illustrated Comprehension and Reporting in Chat

When a request is complex, has moving parts, or asks for confirmation of comprehension, explain the rules in detail **and** include annotated illustrations showing the expected result so the user gets what they see. Once approved (with or without corrections), save those annotated illustrations into `<session>/evidence/` so executing and auditing agents can verify output against that exact standard.

### Example A: Table Column Sizing Rule with Annotated UI Mock-up

State the exact rule in numbered prose, then show how it looks on the live screen with pixel/layout annotations:

![Annotated table column-sizing example](assets/annotated-table-example.jpg)

### Example B: Form Field Reorganization with Annotated UI Screenshot

Explain the exact field placement and responsive behavior, then show the annotated live form screenshot alongside the written-record confirmation:

![Annotated form reorganization example](assets/annotated-form-example.jpg)

## 2. Snippet and Illustration Threshold

| Request Type | What to Include in Chat and Session | What to Omit |
| :--- | :--- | :--- |
| UI, layout, table, or form change | Annotated UI screenshot showing expected result + exact CSS/component rules | Vague prose-only descriptions |
| Targeted code or schema fix | Exact file path, symbol name, and focused code snippet | Unrelated surrounding files |
| Long-form document (e.g., 10-page essay) | Detailed plan, outline, and key structural snippets (e.g., heading titles, specific clause wording) | Full-body prose pasted as a snippet (which would write the deliverable in chat) |

## 3. Parallel Batch Execution (30-Child Example)

Suppose a parent session has 30 approved child issues across UI, backend, and database layers:

1. **Problem Specification Gate:** Confirm all 30 children have their problem, primary evidence, expected-result illustration, and intended fix specified in Maestro. Do not start coding unsettled children.
2. **Pure Implementation Pass (Parallel Batch):** Each child's `tasks.md` separates `## Implementation` from `## Audit and Verification`. Workers implement fixes across all 30 children in parallel/batch, checking off `[x]` only the `## Implementation` tasks and skipping per-child backend tests, DB tests, and visual browser checks.
3. **Consolidated Verification & Targeted Fixes:** Once all 30 implementation passes are `[x]`, run the backend test suite, DB checks, and visual browser audit (comparing against the approved `evidence/` illustrations) in batch, then apply targeted fixes only for any remaining gaps.
