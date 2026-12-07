# Goal: Enforce Deliverable Restraint, Bracket-Necessity Test, and Conservative Information Sharing

## 1. User Intent and Verbatim Instructions

The user requested creating a new parent Maestro session for upcoming refinements (without implementing yet) and confirmed comprehension of the following conundrum, starting with item 4 as a child change:

> 4. If you get the itch to use brackets to contextualise something, ask yourself, suppose i didnt, would the text make sense without it? if the answer is yes. do not use that bracket, and the child responsible for humanwriter work must apply that test. 
> Create a new maestro session, and this test should be included as one of the child changes I will be requesting. do not implement it just yet. 
> check this against context leaking. i am still seeing resistance from agents when it comes to giving information simply because they have it. they use brackets, force context into deliverables, act as morality police (they literally try to "expose" you when they think the issue is immoral instead of refusing to comply or asking for clarification.) for example suppose we are writing a proposal and one of the requirements in the poster is must have been in operation for 3 years. the organisation in question is newly founded. the agent knows that because he has a copy of the incorpration document. He then goes ahead and writes:
> "Despite our organisation being incorporated a few weeks ago... we believe..."
> Now this is the agent trying to be what he believes is transparent. problem is, the form already asks for the incorpration certificate, whether or not he declares it, the reviewer will see the certificate. but when he writes it down like that, our work looks like ai slop, which hurts an already struggling proposal. like wise, the agent gets tempted to boast a little. eg. "our organisation was audited by K and Associates (CPA-K 209/19) who found a ... opinion for our 2024 $300,000,000 grant". The question is, who asked for this information? The reviewer already will see the uploaded audited reports. why should the agent clutter the application with the information not requested or wanted? 
> The agent should be conservative with information sharing. he should absolutely recoil from providing information. it must expressly be approved by the user OR requested by the form UNAMBIGUOUSLY AND EXPRESSLY (not implicitly) and even then, some sensitive information should be confirmed with me cause of the risk of it being a scam.
> Confirm you understand the connundrum I am trying to evade.

## 2. Problem Definition and Primary Evidence

1. **Unnecessary parenthetical brackets:** Agents insert parenthetical contextualization (e.g., `(CPA-K 209/19)`) even when the sentence is completely clear without it, cluttering prose and leaking unrequested particulars.
2. **Context leaking and unsolicited "transparency" / boasting / morality-policing:** Despite existing rules in `human-writer/SKILL.md` §3.11–3.13 and `AGENTS.md` §8.2 / §9.5–9.7, agents still:
   - Volunteer damaging or disqualifying admissions (e.g., `"Despite our organisation being incorporated a few weeks ago..."`) when the supporting incorporation document is already attached for the reviewer, turning the proposal into obvious AI slop.
   - Volunteer unrequested boasting or sensitive audit/financial details (e.g., auditor registration numbers or grant dollar figures) when the audited report is already uploaded and the prompt/form did not expressly ask for them in prose.
   - Act as "morality police" trying to expose perceived issues inside deliverables rather than either refusing unlawful conduct or raising concerns strictly in chat.
3. **Need for strict information-sharing conservatism:** Information may enter a deliverable ONLY when (a) expressly approved by the user, OR (b) unambiguously and expressly requested by the form/template (never implicitly inferred), with sensitive particulars still confirmed with the user first due to scam/phishing risk.

## 3. Children

- `children/2026-12-07-1946-bracket-test-and-info-restraint/` (Child 4: Bracket-Necessity Test, Anti-Context-Leaking, and Conservative Information Sharing in `human-writer`, `documentation`, `AGENTS.md`, and `weak-ai-writing-patterns.md`).

## 4. Non-Negotiable Constraints

- Do NOT implement changes until the user settles all planned children and authorizes implementation.
- `AGENTS.md` must remain strictly `< 2,500` words (`R-001`).
