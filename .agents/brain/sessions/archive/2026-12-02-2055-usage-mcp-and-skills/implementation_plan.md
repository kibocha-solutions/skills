# Implementation Plan: Universal Usage MCP Server and Skill Instructions

## Verified Environment & SDK

- Protocol / SDK: MCP Python SDK `mcp==2.3.0` (`from mcp.server import MCPServer`, `CallToolResult`, `ToolAnnotations`).
- Python environment: `/home/vaelric/.agents/envs/skills-usage-mcp` (Python 3.14.7, `mcp==2.3.0`, `httpx==0.29.0`, `pydantic==2.14.4`, `pytest==9.2.0`).
- Approval mode: `ask`.
- Checkpoint branch: `checkpoint/usage-mcp`.

## Proposed Changes

### 1. Universal `usage-mcp` Package (`[NEW]`)
Location: `coordinator/assets/usage-mcp/`
- `pyproject.toml`: Package metadata, `mcp>=2.0.0,<3.0.0`, `httpx>=0.27.0`, `pydantic>=2.0.0`, entry point `usage-mcp = "usage_mcp.server:main"`.
- `src/usage_mcp/__init__.py`: Package version export.
- `src/usage_mcp/models.py`: Strict Pydantic v2 input/output models (`UsageQueryInput`, `RecordSpendInput`, `SetPlanWindowInput`, `UsageReport`, `ProviderSummary`, `PlanWindow`, `UsageError`).
- `src/usage_mcp/pricing.py`: Model pricing table (USD per 1M input/cached/output tokens) with environment/JSON override support for Gemini, Anthropic, OpenAI, DeepSeek, Jev, and custom models.
- `src/usage_mcp/ledger.py`: Thread-safe/atomic JSONL ledger and plan-window snapshot store (`~/.agents/usage-ledger.jsonl` / `USAGE_MCP_DATA_DIR`), encapsulating persistence (SRP).
- `src/usage_mcp/adapters.py`: `UsageAdapter` protocol (ISP/DIP) + concrete adapters (`AnthropicUsageAdapter`, `OpenAIUsageAdapter`, `DeepSeekBalanceAdapter`, `OpenRouterUsageAdapter`, `LocalLedgerAdapter`) + `AdapterRegistry` (OCP).
- `src/usage_mcp/service.py`: `UsageService` orchestrating queries, spend recording, and provider status without MCP coupling (DIP/SRP).
- `src/usage_mcp/server.py`: `MCPServer("usage-mcp")` with stderr-only logging, `usage_get_status`, `usage_record_spend`, `usage_set_plan_window`, `usage_list_providers`, accurate `ToolAnnotations`, and `CallToolResult(..., is_error=True)` error translation.
- `tests/test_usage_mcp.py`: Unit tests for pricing, ledger, all HTTP adapters (mocked `httpx.MockTransport`), input validation, error handling, and `MCPServer` tool calls.

### 2. Skill Instructions & Guidance (`[MODIFY]` / `[NEW]`)
- `coordinator/references/usage-mcp-guide.md` `[NEW]`: Complete guide covering native exposure research (Claude, ChatGPT/Codex, Gemini, DeepSeek, OpenRouter, Jev), install-if-and-only-if rule, Gemini input guide, client registration JSON (without secrets), and build-from-scratch + publish-with-consent instructions.
- `coordinator/references/heartbeat-and-wake.md` `[MODIFY]`: Update Section 7 (Three-tier usage-limit fallback chain) to reference `usage-mcp` under the install-if-and-only-if condition and accommodate API dollar tracking alongside 5h/weekly plan windows.
- `coordinator/SKILL.md` `[MODIFY]`: Update Section 4.8 to link `references/usage-mcp-guide.md` and state the install-if-and-only-if rule and API dollar tracking.

## Temporary Artifacts & Cleanup

- `/home/vaelric/.agents/envs/skills-usage-mcp`: Recorded in Steward ledger; remove or close with user approval at completion.

## Verification Plan

1. `pytest` in `coordinator/assets/usage-mcp/` passes all unit and MCP surface tests.
2. `python3 -m compileall coordinator/assets/usage-mcp/src` passes.
3. Stdio smoke test confirms zero non-JSON-RPC output on stdout.
4. `bash tools/validate-all.sh` passes all repository checks.
5. `graphify update .` updates the knowledge graph.
6. `python3 /home/vaelric/.gemini/config/skills/steward/scripts/steward.py check` reports zero unaddressed findings.
