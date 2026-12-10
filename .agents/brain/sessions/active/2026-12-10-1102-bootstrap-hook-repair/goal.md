# Goal: Make bootstrap take effect on Claude Code, Antigravity, and Codex

## The user's request

> Comprehensively read /bootstrap. Then activate and wake the hooks, and actually bootstrap this to Claude, Gemini Antigravity and ChatGPT Codex, because it appears bootstrap (and specifically the latest changes in skills) did not effect completely. If there are uncommitted or unpushed changes, address those first, then bootstrap them to make sure that agents, skills, hooks, everything is working and ready to go.

## Problem

Files were synced on all three hosts (commit `88546e7`, 27 skills, matching instruction blocks), but the hosts were not running them.

1. Antigravity rejected `~/.gemini/config/hooks.json`, logged 105 times:

```text
Failed to parse hooks file ~/.gemini/config/hooks.json: invalid hook "steward-guard": SessionStart[0]: command hook must specify 'command'
```

`SessionStart` and `Stop` used the grouped `{"hooks": [...]}` shape. Antigravity's `agy-customizations/docs/hooks.md` requires a flat list of handlers for both.

2. `~/.gemini/config/mcp_config.json` was empty, and `agy mcp list` printed `No MCP servers configured.` The graphify entry sat in `~/.gemini/antigravity/mcp_config.json`.
3. Codex reported all seven hooks as `untrusted` through the app-server `hooks/list` method, so none had run.

## Required skills

bootstrap, graphify, steward, maestro; ci-cd before any commit.

## Success criteria

1. Antigravity loads the hooks file without a parse error.
2. Antigravity lists the graphify MCP server.
3. Each host's alignment, enforcement, and guard scripts run with the expected exit codes.
4. Codex hooks report `trusted`. Only the user can grant this.
