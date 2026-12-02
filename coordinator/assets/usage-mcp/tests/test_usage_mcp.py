"""Unit and MCP surface tests for usage-mcp."""

from __future__ import annotations

import asyncio
import json
from pathlib import Path

import httpx
import pytest
from pydantic import ValidationError as PydanticValidationError

from usage_mcp.adapters import HttpJsonClient
from usage_mcp.ledger import UsageLedger
from usage_mcp.models import (
    UsageGetStatusInput,
    UsageRecordSpendInput,
    UsageSetPlanWindowInput,
)
from usage_mcp.pricing import PricingCatalog
from usage_mcp.server import create_server
from usage_mcp.service import UsageService


def _make_service(tmp_path: Path, transport: httpx.MockTransport | None = None) -> UsageService:
    ledger = UsageLedger(data_dir=tmp_path)
    pricing = PricingCatalog()
    client = HttpJsonClient(httpx.AsyncClient(transport=transport)) if transport else HttpJsonClient()
    return UsageService(ledger=ledger, pricing=pricing, http_client=client)


def test_record_spend_computes_usd_and_aggregates(tmp_path: Path) -> None:
    service = _make_service(tmp_path)
    result = service.record_spend(
        UsageRecordSpendInput(
            provider="gemini",
            model="gemini-2.5-pro",
            input_tokens=1_000_000,
            cached_input_tokens=0,
            output_tokens=500_000,
            session_id="sess-1",
        )
    )
    # 1M * $1.25 + 0.5M * $10.00 = $6.25
    assert result["recorded"]["cost_usd"] == pytest.approx(6.25)
    assert result["used_known_rate"] is True
    assert result["provider_session_usd"] == pytest.approx(6.25)

    jev_result = service.record_spend(
        UsageRecordSpendInput(
            provider="jev",
            model="jev-1",
            input_tokens=2_000_000,
            output_tokens=1_000_000,
            session_id="sess-2",
        )
    )
    assert jev_result["recorded"]["cost_usd"] == pytest.approx(2.50)


def test_record_spend_rejects_zero_inputs(tmp_path: Path) -> None:
    server = create_server(_make_service(tmp_path))
    tool = next(t for t in asyncio.run(server.list_tools()) if t.name == "usage_record_spend")
    assert tool.annotations is not None
    assert tool.annotations.read_only_hint is False

    result = asyncio.run(
        server.call_tool(
            "usage_record_spend",
            {"params": {"provider": "gemini", "model": "gemini-2.5-pro"}},
        )
    )
    assert result.is_error is True
    assert "zero or omitted" in result.content[0].text


def test_plan_window_snapshot_and_status(tmp_path: Path) -> None:
    service = _make_service(tmp_path)
    snapshot = service.set_plan_window(
        UsageSetPlanWindowInput(
            provider="gemini",
            five_hour_used_pct=42.5,
            five_hour_reset_at="2026-12-02T23:00:00Z",
            weekly_used_pct=18.0,
            source="ui_dashboard",
        )
    )
    assert snapshot.five_hour_used_pct == 42.5

    statuses = asyncio.run(service.get_status(UsageGetStatusInput(provider="gemini", window="today")))
    assert len(statuses) == 1
    assert statuses[0].configured is True
    assert statuses[0].plan_window is not None
    assert statuses[0].plan_window.five_hour_used_pct == 42.5


def test_invalid_iso_timestamp_rejected() -> None:
    with pytest.raises(PydanticValidationError):
        UsageSetPlanWindowInput(
            provider="gemini",
            five_hour_used_pct=10.0,
            five_hour_reset_at="not-a-timestamp",
        )


def test_deepseek_balance_adapter(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DEEPSEEK_API_KEY", "sk-test-deepseek")

    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/user/balance"
        return httpx.Response(
            200,
            json={
                "is_available": True,
                "balance_infos": [
                    {"currency": "USD", "total_balance": "14.75", "granted_balance": "0.00"}
                ],
            },
        )

    service = _make_service(tmp_path, httpx.MockTransport(handler))
    results = asyncio.run(service.get_status(UsageGetStatusInput(provider="deepseek")))
    assert len(results) == 1
    assert results[0].balance_usd == pytest.approx(14.75)
    assert results[0].billing_mode == "api_dollars"


def test_openrouter_auth_key_adapter(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("OPENROUTER_MANAGEMENT_KEY", raising=False)
    monkeypatch.setenv("OPENROUTER_API_KEY", "sk-or-test")

    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/api/v1/auth/key"
        return httpx.Response(
            200, json={"data": {"usage": 4.25, "limit": 20.0, "limit_reset": "monthly"}}
        )

    service = _make_service(tmp_path, httpx.MockTransport(handler))
    results = asyncio.run(service.get_status(UsageGetStatusInput(provider="openrouter")))
    assert results[0].spend_usd == pytest.approx(4.25)
    assert results[0].balance_usd == pytest.approx(15.75)
    assert results[0].limit_reset == "monthly"


def test_openai_and_anthropic_admin_adapters(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("OPENAI_ADMIN_API_KEY", "sk-admin-openai")
    monkeypatch.setenv("ANTHROPIC_ADMIN_API_KEY", "sk-ant-admin-test")

    def handler(request: httpx.Request) -> httpx.Response:
        if "openai.com" in str(request.url):
            return httpx.Response(
                200,
                json={"data": [{"results": [{"amount": {"value": 12.34, "currency": "usd"}}]}]},
            )
        return httpx.Response(200, json={"data": [{"cost_usd": 7.89}]})

    service = _make_service(tmp_path, httpx.MockTransport(handler))
    openai_res = asyncio.run(service.get_status(UsageGetStatusInput(provider="openai")))
    anthropic_res = asyncio.run(service.get_status(UsageGetStatusInput(provider="anthropic")))
    assert openai_res[0].spend_usd == pytest.approx(12.34)
    assert anthropic_res[0].spend_usd == pytest.approx(7.89)


def test_upstream_401_translates_safely_without_leaking_key(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    secret = "sk-super-secret-value-999"
    monkeypatch.setenv("DEEPSEEK_API_KEY", secret)

    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(401, text=f"Invalid token {secret}")

    server = create_server(_make_service(tmp_path, httpx.MockTransport(handler)))
    result = asyncio.run(
        server.call_tool("usage_get_status", {"params": {"provider": "deepseek", "window": "today"}})
    )
    assert result.is_error is True
    body = json.loads(result.content[0].text)
    assert body["error"]["operation"] == "fetch_deepseek_usage"
    assert secret not in result.content[0].text


def test_list_providers_tool_surface(tmp_path: Path) -> None:
    server = create_server(_make_service(tmp_path))
    tools = asyncio.run(server.list_tools())
    names = {t.name for t in tools}
    assert names == {
        "usage_list_providers",
        "usage_get_status",
        "usage_record_spend",
        "usage_set_plan_window",
    }
    res = asyncio.run(server.call_tool("usage_list_providers", {}))
    assert res.is_error is False
    data = json.loads(res.content[0].text)
    provider_ids = {p["provider"] for p in data["providers"]}
    assert {"anthropic", "openai", "deepseek", "openrouter", "gemini", "jev", "local"} <= provider_ids
