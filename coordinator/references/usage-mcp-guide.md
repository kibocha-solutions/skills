# Universal Usage MCP Guide (`usage-mcp`)

## Contents

1. Install-if-and-only-if rule
2. Provider native exposure vs. API dollar tracking
3. Universal `usage-mcp` architecture and Gemini input guide
4. Installation and client registration
5. Building from scratch and publishing with user consent

## 1. Install-if-and-only-if rule

Install and register `usage-mcp` **if and only if** the active host runtime (such as Gemini or Antigravity) does not natively expose a usage-inspection tool.

1. As of 2026-12-02, **Gemini and Antigravity do not natively expose a usage or quota tool to the model**. Install `usage-mcp` when operating in Gemini or Antigravity, or when tracking pay-as-you-go API dollar spend across providers.
2. **Claude Code** natively exposes `/usage` (5-hour and weekly plan windows) and `/cost` (local session API dollar estimate). **OpenAI Codex CLI** natively exposes `/status` and `/usage` (session tokens and plan windows), though it does not natively calculate API dollar costs.
3. When a host natively exposes the required plan-window or session-cost metric, prefer the native host tool or command first. Use `usage-mcp` to fill gaps: Gemini plan/API tracking, OpenAI/Codex API dollar tracking, organization-level Anthropic/OpenAI billing queries, DeepSeek/OpenRouter balance checks, and custom models such as `jev`.

## 2. Provider native exposure vs. API dollar tracking

| Provider / Host | Native Plan Window Exposure | Native API Dollar Exposure | `usage-mcp` Adapter & Endpoint |
| :--- | :--- | :--- | :--- |
| **Gemini / Antigravity** | None exposed to model | None exposed to model | `LocalLedgerAdapter` (`spend_ledger.jsonl`, `plan_windows.json`) |
| **Claude Code / Anthropic** | `/usage` command in CLI | `/cost` (local session only; no org billing tool) | `AnthropicUsageAdapter`: `GET /v1/organizations/analytics/cost` (`ANTHROPIC_ADMIN_API_KEY`) + local ledger |
| **Codex CLI / OpenAI** | `/status` and `/usage` commands | None natively in CLI | `OpenAIUsageAdapter`: `GET /organization/costs` (`OPENAI_ADMIN_API_KEY`) + local ledger |
| **DeepSeek** | Not applicable (API billing) | None natively to model | `DeepSeekBalanceAdapter`: `GET https://api.deepseek.com/user/balance` (`DEEPSEEK_API_KEY`) |
| **OpenRouter** | Not applicable (API billing) | None natively to model | `OpenRouterUsageAdapter`: `GET /api/v1/auth/key` (`OPENROUTER_API_KEY`) or `/api/v1/credits` (`OPENROUTER_MANAGEMENT_KEY`) |
| **Jev / Local / Other** | Host-dependent | None natively to model | `LocalLedgerAdapter`: configurable USD-per-1M-token rates (`USAGE_MCP_PRICING_PATH`) |

## 3. Universal `usage-mcp` architecture and Gemini input guide

The reference implementation lives in [usage-mcp](../assets/usage-mcp/pyproject.toml) using the MCP Python SDK (`mcp>=2.0.0,<3.0.0`, `MCPServer` over `stdio`), strict Pydantic v2 schemas, `stderr`-only logging, and `is_error=True` error responses that never expose API keys or stack traces.

### Tool input contract for Gemini and other models

1. **`usage_list_providers`** (no arguments, read-only): Call first to inspect which providers have live billing API keys or local ledger records configured.
2. **`usage_get_status`** (`params`):
   - `provider`: `"all"` (default) or one of `"anthropic"`, `"openai"`, `"deepseek"`, `"openrouter"`, `"gemini"`, `"jev"`, `"local"`.
   - `window`: `"today"` (default), `"session"`, `"7d"`, or `"30d"`.
   - `session_id`: Optional alphanumeric/hyphen/colon identifier (`^[A-Za-z0-9._:-]+$`) used when `window="session"`.
3. **`usage_record_spend`** (`params`):
   - `provider` (required): Concrete provider ID (e.g. `"gemini"`, `"jev"`, `"deepseek"`).
   - `model` (required): Model name for pricing lookup (e.g. `"gemini-2.5-pro"`, `"deepseek-chat"`, `"jev-1"`).
   - `input_tokens`, `cached_input_tokens`, `output_tokens`: Non-negative integers (`>= 0`).
   - `cost_usd`: Optional explicit USD amount; when omitted, cost is computed from `PricingCatalog`. At least one token count or `cost_usd` must be positive.
   - `session_id`: Optional session grouping identifier.
4. **`usage_set_plan_window`** (`params`):
   - `provider` (required): Concrete provider ID.
   - `five_hour_used_pct` / `weekly_used_pct`: Float between `0.0` and `100.0` (at least one required).
   - `five_hour_reset_at` / `weekly_reset_at`: Valid ISO-8601 UTC timestamp (e.g. `"2026-12-02T23:00:00Z"`).
   - `source`: Observation source (e.g. `"ui_dashboard"`, `"cli"`, `"manual"`).

## 4. Installation and client registration

Install into an isolated `uv` tool or virtual environment (using Python 3.11+):

```bash
uv tool install --from /path/to/skills/coordinator/assets/usage-mcp usage-mcp
```

Register the `stdio` server in the host configuration without embedding secrets in shared config files (pass API keys via the host environment or a secret manager wrapper):

- **Google Antigravity** (`~/.gemini/antigravity/mcp_config.json`):

```json
{
  "mcpServers": {
    "usage": {
      "command": "usage-mcp",
      "args": []
    }
  }
}
```

- **Gemini CLI** (`~/.gemini/settings.json`), **Claude Code** (`~/.claude.json`), **Copilot** (`~/.copilot/mcp-config.json`), and **Codex** (`~/.codex/config.toml`) accept the same `usage-mcp` stdio command.

## 5. Building from scratch and publishing with user consent

When the prebuilt `usage-mcp` package is unavailable or an environment requires a custom provider adapter:

1. Verify the installed MCP SDK major version (`mcp>=2.0.0,<3.0.0` uses `from mcp.server import MCPServer`) per `mcp-builder/SKILL.md`.
2. Structure the project with separated `models.py`, `pricing.py`, `ledger.py`, `adapters.py`, `service.py`, and `server.py` modules following `core-engineering/SKILL.md` (SRP, OCP adapter registry, DIP service injection, composition for HTTP clients).
3. Keep `stdout` strictly JSON-RPC, route all logs to `sys.stderr`, validate inputs with Pydantic `Field` bounds, and return `CallToolResult(..., is_error=True)` with safe causes and corrective actions.
4. Verify with `python -m compileall`, `pytest`, and a `stdio` `initialize` smoke test before registration.
5. **User consent gate**: Obtain explicit user consent before publishing the package, modifying host MCP configuration files, or committing new credentials/endpoints to a shared repository.
