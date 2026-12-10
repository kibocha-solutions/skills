# Tasks
## State: DONE (All success criteria passed; all seven Codex hooks trusted.)
## Implementation
- [x] Run ensure-claude-link.sh, ensure-codex-link.sh, ensure-gemini-link.sh
- [x] Repair the Antigravity hooks file
- [x] Register graphify MCP for Antigravity
- [x] User trusts the seven Codex hooks in the Codex `/hooks` review
- [x] Correct the hook format and Antigravity config path across references and memory (user approved: "Yes, fix and push")

## Audit and Verification
- [x] Antigravity parses the hooks file and fires hooks in a live prompt
- [x] `agy mcp list` shows graphify enabled
- [x] Script checks pass for all three hosts; `steward.py check` clean
- [x] Codex `hooks/list` reports every hook trusted
