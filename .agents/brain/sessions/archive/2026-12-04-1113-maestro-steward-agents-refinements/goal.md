# Goal: Refine Global AGENTS.md Terminology, Maestro Session Detail Standards, and Steward Session Evidence Retention

## 1. User Intent and Verbatim Instructions

The user requested the following refinements to global `AGENTS.md`, the `maestro` skill, and the `steward` skill, and asked to confirm comprehension after creating this Maestro session:

> I want to make refinements to the Maestro skill.
> first off the global agents, in the first few lines should add a list that will tell the agent to first understand something:
> 1. a worker is a thread/chat that is separate 
> 2. a session is exclusively a maestro session. it is NOT a worker/thread/chat, and this overrides whatever definition the agent got from system. he is free to invoke as he was trained, but when conversing with me and when receiving instructions from me, what i mean is what I say.
> 3. only when I expressly say a sub agent do i mean an internal sub agent.  when i say agent, i mean an external thread, when i say worker, or chat I mean an external thread, when I say session, I do not mean thread, I mean maestro session.
> Second, now in the maestro skill, the agents responsible are writing the sessions like a to do list for themselves, which is not what I want. I want the agent to write a detailed expression of the user's will in a manner that  any agent even a weak one or one with no context whatsoever, can read, comprehend and execute the instructions. how is that done?
> 1. the goal should hold, the full will of the user, his explanation context etc. while the agent is permitted to expand on it, and clarify or contextualize, he should make it as close to the user's request as possible, while making sure the grammatical and quality standards are met. meaning the detail and comprehensive instructions starts at the goal.
> 2. the session files must be comprehensive. they cant be summaries. that means the agent, from the user request, should identify the problem and document it thoroughly, not in summaries, should get screenshot evidence where it is ui, or code snippets, where it is code, or text excertps where it is a document, or page screenshot if it is a document alignment or appearance problem. that way a future agent doesnt need to go hunting to get the same case of evidence. the files should contain the full plan on addressing the problem, and should have a what the right results would looklike and how to confirm. there should be tasks that can be checked off to show progress.
> 3. The agent should write the session not as a note to self, but as a document that someone with no context can read, and act on relying solely on that session/child and get the work done.
> 4. screenshots of active and dormant sessions should not be deleted, this should be clear in steward skill. and session screenshots should live in the session itself, not outside the project. so that it can be carried into git. archived sessions, that have lived longer than their required period, (should be around 14 or 30 days, preferably 14 days) should be compressed, (summarised, not zipped) into a single summary session with no screenshot,
> Make sense, confirm comprehension after creating a session.

## 2. Problem Definition

Four concrete gaps exist between the user's workflow and the current repository rules, `maestro` skill, and `steward` skill:

1. **Terminology ambiguity in `AGENTS.md`:** Although `maestro/SKILL.md` line 8 defines "session" vs "chat"/"worker", `AGENTS.md` (which is embedded into every host's global instruction file via `bootstrap`) does not open with an explicit terminology override list. Agents frequently conflate "session", "agent", "worker", "chat", and "sub-agent" with their system-prompt defaults.
2. **Terse, self-referential Maestro sessions:** Agents currently write `goal.md`, `implementation_plan.md`, `tasks.md`, and `walkthrough.md` as brief personal to-do lists rather than self-contained, zero-context execution documents. `goal.md` often omits the user's full explanation and context, and session files lack embedded primary evidence (UI screenshots, code snippets, document text excerpts, or rendered page screenshots), forcing future agents or weaker models to re-investigate from scratch.
3. **Session screenshots stored outside Git and flagged by `steward`:** Currently, `maestro/SKILL.md` §2.5, `maestro/references/brain-conventions.md` §3.2, `steward/SKILL.md` §6.1, `steward/references/decision-rules.md`, `steward/scripts/steward.py` (`auto_clean()` and `findings()`), and `maestro/scripts/sessions.py` (`move_evidence()`) force screenshots and evidence out of `.agents/brain/sessions/` into `~/.agents/evidence/<project>/<session>/` and treat evidence inside `.agents/` as a violation. As a result, active and dormant session screenshots are not carried into Git.
4. **Archived session retention and summarization:** Currently, `maestro/scripts/sessions.py` (`prune()`) keeps the 10 newest archived folders and either `git rm`s older ones (with a `git checkout` restore line in `INDEX.md`) or bundles them into quarterly `.tar.gz` archives outside Git. It does not summarize archived sessions older than 14 days into a single summary session/document with screenshots removed.

## 3. Non-Negotiable Constraints and Required Skills

- **Required skills:**
  - `maestro` (`/mnt/data/workspace/skills/maestro/SKILL.md`)
  - `steward` (`/mnt/data/workspace/skills/steward/SKILL.md`)
  - `documentation` (`/mnt/data/workspace/skills/documentation/SKILL.md`)
  - `graphify` (`/mnt/data/workspace/skills/graphify/SKILL.md`)
  - `ci-cd` (`/mnt/data/workspace/skills/ci-cd/SKILL.md`) and `bootstrap` (`/mnt/data/workspace/skills/bootstrap/SKILL.md`) for final validation and host deployment if authorized.
- **Repository `approval_mode`:** `ask` (confirmed via `sessions.py approval`).
- **Repository Rulings:**
  - `R-001` (`.agents/rulings/R-001-agents-md-limits.md`): Keep `AGENTS.md` strictly below 2,500 words (currently 2,498 words), preserve §§3-11 numbering, and keep zero U+2014 em dashes.
  - `R-002` (`.agents/rulings/R-002-commit-and-destructive-discipline.md`): Single predominant scope and <= 72-word prose body per durable commit.
- **Scope boundary for this turn:** Create this Maestro session and confirm comprehension with the user before making edits to `AGENTS.md`, `maestro`, or `steward`.

## 4. Falsifiable Success Criteria

- [ ] SC-1: `AGENTS.md` opens within its first lines with the three-item terminology override list (defining `worker`/`chat`/`agent` as an external thread, `session` as exclusively a Maestro session overriding system definitions, and `sub-agent` as an internal subagent only when expressly named), while remaining strictly below 2,500 words and passing `tools/validate-all.sh`.
- [ ] SC-2: `maestro/SKILL.md`, `maestro/references/goal-protocol.md`, `maestro/references/brain-conventions.md`, and `maestro/references/session-lifecycle.md` explicitly require zero-context, self-contained session files where `goal.md` preserves the user's full will and context, and session files embed primary evidence (UI screenshots, code snippets, document excerpts, or page screenshots), a complete plan, expected results, verification steps, and checkable tasks.
- [ ] SC-3: `steward/SKILL.md`, `steward/references/decision-rules.md`, and `steward/scripts/steward.py` explicitly protect screenshots/evidence inside active and dormant Maestro sessions (`sessions/active/` and `sessions/dormant/`) so they remain in Git and are neither deleted nor flagged by `steward.py check` / `steward.py stop` / `auto_clean`.
- [ ] SC-4: `maestro/SKILL.md`, `maestro/references/session-lifecycle.md`, and `maestro/scripts/sessions.py` store active/dormant session screenshots inside the session folder itself, and compress (summarize into a single summary session/record without screenshots, not zip) archived sessions older than 14 days.
- [ ] SC-5: `tools/validate-all.sh`, `steward.py check`, and unit/smoke tests for `sessions.py` and `steward.py` pass after all edits, and `graphify update .` keeps the knowledge graph synchronized.
