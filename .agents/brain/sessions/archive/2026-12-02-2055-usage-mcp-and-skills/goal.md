# Goal: Universal Usage MCP Server and Usage-Monitoring Skill Instructions

## User Request Summary

Build a universal, clean-coded MCP server for tracking LLM/agent usage across both subscription plan windows (5-hour and weekly percentages/resets) and API dollar spend, with clear guidance and skill instructions.

## Core Requirements

1. **Universal MCP Server (`usage-mcp`)**:
   - Written in Python using the official MCP SDK (`mcp==2.3.0`), `stdio` transport, strict stderr logging, clean stdout JSON-RPC.
   - Clean OOP/SOLID architecture compliant with `core-engineering/SKILL.md` (SRP, OCP, LSP, ISP, DIP, composition over inheritance, DRY, KISS, YAGNI, Law of Demeter).
   - Proper error handling (`CallToolResult(..., is_error=True)` with safe cause and corrective input; never expose secrets, stack traces, or internal paths).
   - Strict Pydantic input schemas with clear field descriptions, bounds, and defaults so Gemini and other models can call every tool reliably.
   - Supports **both** billing models:
     - **Subscription plan windows** (5-hour and weekly usage % and reset timestamps, via local state snapshots when host UI/CLI does not expose an API).
     - **API usage in dollars (`USD`)**:
       - Anthropic Usage & Cost Analytics API (`/v1/organizations/analytics/cost`, `/v1/organizations/analytics/usage`)
       - OpenAI Admin Costs API (`/v1/organization/costs`)
       - DeepSeek User Balance API (`/user/balance`)
       - OpenRouter Key & Credits API (`/api/v1/auth/key`, `/api/v1/credits`)
       - Local JSONL token-and-cost ledger for any model or provider without a billing API (Gemini, Jev, DeepSeek inference-only, local/custom models), with configurable per-1M-token USD pricing.
2. **Skill Instructions & Guidance**:
   - Update `coordinator/SKILL.md` and `coordinator/references/heartbeat-and-wake.md` (Section 7) and add `coordinator/references/usage-mcp-guide.md`.
   - Expressly state that `usage-mcp` must be installed **if and only if** Gemini (or the active host) does not natively expose a usage tool. As of today, Gemini does not, while Claude Code (`/usage`, `/cost`) and OpenAI Codex CLI (`/status`, `/usage`) expose native plan-window commands (and Claude Code exposes local session `/cost`), though neither exposes organization-wide API dollar billing to the model without Admin API integration.
   - Include build-from-scratch instructions for agents in custom environments and require explicit user consent before publishing or registering.

## Required Skills

- `graphify`, `steward`, `maestro`, `mcp-builder`, `core-engineering`, `skill-creator`, `documentation`, `coordinator`

## Acceptance Criteria

1. `coordinator/assets/usage-mcp/` contains a complete, installable Python package (`pyproject.toml`, `src/usage_mcp/`, `tests/`) with `mcp>=2.0.0,<3.0.0`.
2. Unit tests cover all provider adapters, local ledger, error handling (`is_error=True`), schema validation, and stdio MCP protocol cleanliness.
3. `coordinator/SKILL.md`, `coordinator/references/heartbeat-and-wake.md`, and `coordinator/references/usage-mcp-guide.md` document the install-if-and-only-if rule, research findings, Gemini input guidance, and build-from-scratch + publish-with-consent instructions.
4. `tools/validate-all.sh`, `pytest`, `graphify update .`, and `steward.py check` all pass with zero errors.
