# Goal: Default to Full Legal Name Without Unrequested Acronyms

## 1. User Intent and Verbatim Instructions

Parent goal: [../../goal.md](../../goal.md).

The user requested the following rule (held in `PLANNING`, do not implement yet, and do not leak any real organization name or acronym as an example—use a fictional example such as `Kestrel Community Initiative` without `(KCI)`):
- By default, when referencing an organization in any deliverable, form, or proposal, use its **full legal name** without appending a parenthetical acronym (for example, `Kestrel Community Initiative`, never `Kestrel Community Initiative (KCI)`).
- An acronym is an informal short form that is neither the legal name nor necessary by default.
- Include an acronym **only** when:
  1. The input field or form instructions expressly ask for it (e.g., `Legal name (including acronym)`), OR
  2. A separate `Acronym` / `Short Name` field is provided on the form.
- When neither applies, assume the acronym is not required unless the form expressly requires otherwise.
- **Prose and Legal Document Introduction Rule:**
  - In general prose (e.g., proposals, narratives), introduce the acronym **once** at the first, most logical place (`Kestrel Community Initiative (KCI) is a women-led...`), then use either `KCI` or `Kestrel Community Initiative` interchangeably—never repeating `Full Name (ACRONYM)` together again.
  - In legal instruments (`legalese`), introduce the short name once using `hereinafter` at the first, most logical place (`The Kestrel Community Initiative (hereinafter "KCI")...`), then refer to it as `KCI` (or `hereinafter "the Client"`, `hereinafter "the Authority"`), and always use `is` (never `means`) for definitions (`A Person is...`, `A court of competent jurisdiction is...`).

## 2. Falsifiable Success Criteria

- [ ] SC-1: `human-writer/SKILL.md` and `documentation/references/ngo-and-donor-narrative.md` (and `communications/SKILL.md` if applicable) require using the organization's full legal name by default without parenthetical acronyms, permitting acronyms only when a separate acronym field exists or the form instructions expressly request `Legal name (including acronym)`.
- [ ] SC-2: All examples use a fictional organization name (never a real client/organization name).
