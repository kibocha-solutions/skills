# Implementation Plan: Deliverable Restraint and Refinements (Parent)

## 1. Objective

Collect, specify, and settle each child refinement requested by the user (starting with Child 4: bracket-necessity test and conservative information-sharing / anti-context-leaking rules), then implement all settled children in batch once authorized.

## 2. Child Sessions

1. `2026-12-07-1946-bracket-test-and-info-restraint`: Add the bracket-necessity test, strict conservative information-sharing gate (express user approval OR unambiguous express form request + sensitive-data scam-risk confirmation), and explicit prohibition on unsolicited "transparency" admissions, boasting, and morality-policing inside deliverables.

## 3. Verification Plan

- Confirm each child is marked settled after user alignment.
- After authorized batch implementation, run `./tools/validate-all.sh`, `steward.py check`, and `graphify update .`.
