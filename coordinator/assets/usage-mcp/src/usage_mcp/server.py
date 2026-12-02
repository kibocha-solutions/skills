"""Stdio MCP server exposing universal usage and API dollar-spend tools."""

from __future__ import annotations

import json
import logging
import sys
from typing import Any

from mcp.server import MCPServer
from mcp.types import CallToolResult, TextContent, ToolAnnotations

from usage_mcp.models import (
    UsageError,
    UsageGetStatusInput,
    UsageRecordSpendInput,
    UsageSetPlanWindowInput,
)
from usage_mcp.service import UsageService

logging.basicConfig(stream=sys.stderr, level=logging.INFO)
logger = logging.getLogger("usage-mcp")

SERVER_INSTRUCTIONS = (
    "Universal usage and API dollar-spend tracker. Call usage_list_providers first to see "
    "which providers have live billing API keys or local ledger entries configured. Use "
    "usage_get_status to check plan-window percentages or USD spend. Use usage_record_spend "
    "to log token usage or USD cost for pay-as-you-go API models (such as Gemini, Jev, or "
    "DeepSeek), and usage_set_plan_window to store observed 5-hour or weekly subscription "
    "percentages when the host does not expose them natively."
)


def _ok_result(payload: dict[str, Any]) -> CallToolResult:
    return CallToolResult(
        content=[TextContent(type="text", text=json.dumps(payload, indent=2))],
        structured_content=payload,
        is_error=False,
    )


def _error_result(exc: UsageError) -> CallToolResult:
    payload = {
        "error": {
            "operation": exc.operation,
            "cause": exc.safe_cause,
            "corrective_action": exc.corrective_action,
        }
    }
    return CallToolResult(
        content=[TextContent(type="text", text=json.dumps(payload, indent=2))],
        structured_content=payload,
        is_error=True,
    )


def create_server(service: UsageService | None = None) -> MCPServer:
    """Construct and configure the MCPServer instance."""
    svc = service or UsageService()
    mcp = MCPServer(
        name="usage-mcp",
        title="Universal Usage & Cost Tracker",
        instructions=SERVER_INSTRUCTIONS,
    )

    @mcp.tool(
        name="usage_list_providers",
        description=(
            "List supported LLM providers, whether live billing credentials or local "
            "records are configured, and which billing modes are available."
        ),
        annotations=ToolAnnotations(
            title="List Usage Providers",
            read_only_hint=True,
            destructive_hint=False,
            idempotent_hint=True,
            open_world_hint=False,
        ),
    )
    async def usage_list_providers() -> CallToolResult:
        capabilities = [cap.model_dump() for cap in svc.list_providers()]
        return _ok_result({"providers": capabilities})

    @mcp.tool(
        name="usage_get_status",
        description=(
            "Query live API dollar spend, remaining credit balance, and/or subscription "
            "5-hour and weekly plan-window status for one provider or all configured providers."
        ),
        annotations=ToolAnnotations(
            title="Get Usage & Cost Status",
            read_only_hint=True,
            destructive_hint=False,
            idempotent_hint=True,
            open_world_hint=True,
        ),
    )
    async def usage_get_status(params: UsageGetStatusInput) -> CallToolResult:
        try:
            results = await svc.get_status(params)
        except UsageError as exc:
            return _error_result(exc)
        return _ok_result(
            {
                "window": params.window,
                "results": [item.model_dump() for item in results],
            }
        )

    @mcp.tool(
        name="usage_record_spend",
        description=(
            "Record token consumption or explicit USD spend for any model and provider "
            "(including Gemini, Jev, DeepSeek, or custom models) into the local ledger."
        ),
        annotations=ToolAnnotations(
            title="Record API Token or Dollar Spend",
            read_only_hint=False,
            destructive_hint=False,
            idempotent_hint=False,
            open_world_hint=False,
        ),
    )
    async def usage_record_spend(params: UsageRecordSpendInput) -> CallToolResult:
        try:
            summary = svc.record_spend(params)
        except UsageError as exc:
            return _error_result(exc)
        return _ok_result(summary)

    @mcp.tool(
        name="usage_set_plan_window",
        description=(
            "Store an observed 5-hour or weekly subscription plan-window percentage and "
            "reset timestamp for a provider when the host UI/CLI does not expose an API."
        ),
        annotations=ToolAnnotations(
            title="Set Plan Window Snapshot",
            read_only_hint=False,
            destructive_hint=False,
            idempotent_hint=True,
            open_world_hint=False,
        ),
    )
    async def usage_set_plan_window(params: UsageSetPlanWindowInput) -> CallToolResult:
        try:
            snapshot = svc.set_plan_window(params)
        except UsageError as exc:
            return _error_result(exc)
        return _ok_result({"plan_window": snapshot.model_dump()})

    return mcp


def main() -> None:
    """Run the usage-mcp stdio server."""
    logger.info("Starting usage-mcp stdio server")
    server = create_server()
    server.run(transport="stdio")


if __name__ == "__main__":
    main()
