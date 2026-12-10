# Walkthrough

Bootstrap now takes effect on Claude Code, Antigravity, and Codex: Antigravity hooks and graphify MCP were repaired, the setup references were corrected and pushed, and all seven Codex hooks are trusted.

## Record

1. Repository was clean and level with `origin/main` at `88546e7`; nothing needed committing or pushing before bootstrap.
2. All three skill mirrors were at `88546e7` with 27 skills; instruction blocks matched `AGENTS.md`.
3. Repaired the Antigravity hooks file. Live check with `agy -p` logged `loaded 2 named hooks from 1 hooks.json file(s)` and no parse error; the Stop hook fired in that conversation.
4. `agy mcp add` registered graphify; `agy mcp list` shows it `enabled`. `graphify-mcp` answered `tools/list` with 13 tools.
5. For each host: `ensure-*` printed `{"suppressOutput": true}`, `enforce-*` exited 0, `steward.py pre` refused `podman run alpine true` with exit 2, `system-profile.sh --brief` printed a summary. Antigravity's payload form returned `{"decision": "deny"}`.
6. Codex `skills/list` loaded 27 skills with no errors; `hooks/list` reported seven `untrusted` hooks.
7. `graphify update .` found no changed files.
8. `system-profile.sh` run by hand without redirected stdin waits for input; run it with `</dev/null`.

## Observations not acted on

1. Claude Code has a built-in `/steward` command that takes the name of the repository's `steward` skill, so the skill is absent from Claude's skill list. Its hooks still run because they call the scripts by path.
2. `.agents/brain/sessions/active/2026-12-07-1946-deliverable-restraint-and-info-restraint/` holds only a child `tasks.md` and appears to be a leftover of the archived session `2026-12-07-1946-deliverable-restraint-and-refinements`.
3. `enforce-gemini-rules.sh` injects the full directive before every model call; Antigravity's hook guide advises limiting it to `invocationNum == 0`.

## Source correction

The user approved with "Yes, fix and push". `bootstrap/references/hook-registration.md` now shows the full Antigravity hooks file and the nested Claude Code shape. The Antigravity MCP path was corrected there and in the bootstrap audit example, the coordinator usage guide, the graphify environment setup, both interface-design files, and project memory. All JSON blocks in the reference parse, the Antigravity block equals the live configuration, and `tools/validate-all.sh` passed for 27 skills.

## Codex trust

The bundled CLI at `/usr/lib/chatgpt/resources/codex` needs `--no-daemon` to start its interactive screen. The user approved the hooks there, and the app-server `hooks/list` method then reported all seven as `trusted` and enabled with no warnings or errors.
