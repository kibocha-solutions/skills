# Implementation plan

## Objective and expected result

Every installed host runs the current skills, rules, and hooks. GitHub Copilot and Gemini CLI are not installed and stay untouched.

## Changes

1. [MODIFY] `~/.gemini/config/hooks.json`: flatten `steward-guard.SessionStart` and `steward-guard.Stop`; make the alignment hook print `{}` because Antigravity parses hook output strictly.
2. [MODIFY] `~/.gemini/config/mcp_config.json`: `agy mcp add graphify ~/.local/bin/graphify-mcp`.
3. [NEW then DELETE] `~/.gemini/config/hooks.json.bak`, ledgered, removed after Antigravity parsed the new file.
4. [MODIFY, approved by the user] `bootstrap/references/hook-registration.md`: add the Antigravity `SessionStart`/`Stop` schema and the `~/.gemini/config/mcp_config.json` path; correct the flat `UserPromptSubmit` and `SessionStart` examples for Claude Code. `graphify/references/environment-setup.md` and `.agents/memory/gemini-antigravity-mcp-registration.md` name the old MCP path too.

## Verification

1. Run each Antigravity hook with a synthetic payload, then one live `agy -p` prompt and read its log.
2. `agy mcp list`.
3. Run each host's `ensure-*`, `enforce-*`, `steward.py pre`, and `system-profile.sh --brief`.
4. Codex app-server `hooks/list` and `skills/list`.
