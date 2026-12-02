# Walkthrough

## Phase 1: Orient & Setup
- Verified `mcp==2.3.0` in `/home/vaelric/.agents/envs/skills-usage-mcp` (Python 3.14.7).
- Confirmed `MCPServer` from `mcp.server`, `ToolAnnotations`, and `CallToolResult` APIs.
- Created checkpoint branch `checkpoint/usage-mcp`.

## Phase 2: Universal `usage-mcp` Server
- Implemented `coordinator/assets/usage-mcp/` (`models.py`, `pricing.py`, `ledger.py`, `adapters.py`, `service.py`, `server.py`).
- Added `tests/test_usage_mcp.py` covering pricing, local ledger, plan-window snapshots, DeepSeek/OpenRouter/OpenAI/Anthropic adapters, safe error translation, and MCP tool surface.
- Verified with `compileall`, `pytest` (9 passed in 0.76s), and `stdio` `initialize` smoke test.

## Phase 3: Skill Instructions & Guidance
- Created `coordinator/references/usage-mcp-guide.md` with install-if-and-only-if rule, native vs API dollar exposure matrix, Gemini input contract, client registration JSON, and build-from-scratch + publish-with-consent guidance.
- Updated `coordinator/references/heartbeat-and-wake.md` Section 7 and `coordinator/SKILL.md` Section 4.8.

## Phase 4: Verification & Cleanup
- Re-read all created/modified Markdown files in full.
- `bash tools/validate-all.sh` passed (`26 skills passed structural, prose, link, JSON, XML, and Python checks`).
- `graphify update .` rebuilt graph (997 nodes, 2444 edges, 65 communities).
- Removed throwaway test venv `/home/vaelric/.agents/envs/skills-usage-mcp` and closed Steward ledger entry (`steward check: clean`).
