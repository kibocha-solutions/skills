"""Provider usage and cost adapters with shared HTTP client composition."""

from __future__ import annotations

import os
from abc import ABC, abstractmethod
from datetime import datetime, timedelta, timezone
from typing import Any

import httpx

from usage_mcp.ledger import UsageLedger
from usage_mcp.models import (
    ProviderCapability,
    ProviderUsageResult,
    UpstreamApiError,
    UsageWindow,
)

MAX_RESPONSE_BYTES = 1_048_576
DEFAULT_TIMEOUT_SECONDS = 10.0


class HttpJsonClient:
    """Bounded async HTTP JSON client with safe error translation."""

    def __init__(self, client: httpx.AsyncClient | None = None) -> None:
        self._client = client

    async def get_json(
        self,
        *,
        provider: str,
        url: str,
        headers: dict[str, str],
        params: dict[str, str | int] | None = None,
    ) -> dict[str, Any]:
        """Execute a bounded GET request and return parsed JSON object."""
        owns_client = self._client is None
        client = self._client or httpx.AsyncClient(timeout=DEFAULT_TIMEOUT_SECONDS)
        try:
            response = await client.get(url, headers=headers, params=params)
        except httpx.TimeoutException as exc:
            raise UpstreamApiError(
                operation=f"fetch_{provider}_usage",
                safe_cause=f"{provider} billing API timed out after {DEFAULT_TIMEOUT_SECONDS:.0f}s.",
                corrective_action="Retry the request or use local ledger tracking.",
            ) from exc
        except httpx.HTTPError as exc:
            raise UpstreamApiError(
                operation=f"fetch_{provider}_usage",
                safe_cause=f"Network error contacting {provider} billing API.",
                corrective_action="Verify network connectivity and endpoint availability.",
            ) from exc
        finally:
            if owns_client:
                await client.aclose()

        if response.status_code in (401, 403):
            raise UpstreamApiError(
                operation=f"fetch_{provider}_usage",
                safe_cause=f"{provider} rejected the API credential (HTTP {response.status_code}).",
                corrective_action=f"Verify that the configured {provider} API or Admin key is valid and has billing scope.",
            )
        if response.status_code == 429:
            raise UpstreamApiError(
                operation=f"fetch_{provider}_usage",
                safe_cause=f"{provider} billing API rate limit exceeded (HTTP 429).",
                corrective_action="Wait before retrying or query local ledger state.",
            )
        if response.status_code >= 400:
            raise UpstreamApiError(
                operation=f"fetch_{provider}_usage",
                safe_cause=f"{provider} billing API returned HTTP {response.status_code}.",
                corrective_action="Check provider service status and query parameters.",
            )

        if len(response.content) > MAX_RESPONSE_BYTES:
            raise UpstreamApiError(
                operation=f"fetch_{provider}_usage",
                safe_cause=f"{provider} billing response exceeded 1 MiB safety limit.",
                corrective_action="Narrow the requested time window.",
            )

        try:
            payload = response.json()
        except ValueError as exc:
            raise UpstreamApiError(
                operation=f"fetch_{provider}_usage",
                safe_cause=f"{provider} returned non-JSON billing data.",
                corrective_action="Check upstream API compatibility.",
            ) from exc

        if not isinstance(payload, dict):
            raise UpstreamApiError(
                operation=f"fetch_{provider}_usage",
                safe_cause=f"{provider} returned an unexpected JSON shape.",
                corrective_action="Check upstream API compatibility.",
            )
        return payload


class UsageAdapter(ABC):
    """Abstract interface for provider usage and dollar-spend adapters."""

    provider_id: str
    env_var_hint: str
    supports_live_api_dollars: bool

    def __init__(self, ledger: UsageLedger) -> None:
        self._ledger = ledger

    @abstractmethod
    def is_configured(self) -> bool:
        """Return True when live API credentials or local records exist."""

    @abstractmethod
    async def fetch_usage(
        self,
        window: UsageWindow,
        session_id: str | None = None,
    ) -> ProviderUsageResult:
        """Fetch usage, balance, or dollar spend for the requested window."""

    def capability(self) -> ProviderCapability:
        """Return non-secret capability metadata for discovery."""
        return ProviderCapability(
            provider=self.provider_id,
            configured=self.is_configured(),
            billing_mode="api_dollars" if self.supports_live_api_dollars else "hybrid",
            env_var_hint=self.env_var_hint,
            supports_live_api_dollars=self.supports_live_api_dollars,
            supports_local_ledger=True,
        )

    def _window_range(self, window: UsageWindow) -> tuple[datetime, datetime]:
        now = datetime.now(timezone.utc)
        if window in ("today", "session"):
            start = now.replace(hour=0, minute=0, second=0, microsecond=0)
        elif window == "7d":
            start = now - timedelta(days=7)
        else:
            start = now - timedelta(days=30)
        return start, now


class AnthropicUsageAdapter(UsageAdapter):
    """Queries Anthropic Organization Cost Analytics API or local ledger."""

    provider_id = "anthropic"
    env_var_hint = "ANTHROPIC_ADMIN_API_KEY"
    supports_live_api_dollars = True

    def __init__(self, ledger: UsageLedger, http: HttpJsonClient) -> None:
        super().__init__(ledger)
        self._http = http

    def is_configured(self) -> bool:
        return bool(os.environ.get("ANTHROPIC_ADMIN_API_KEY", "").strip())

    async def fetch_usage(
        self,
        window: UsageWindow,
        session_id: str | None = None,
    ) -> ProviderUsageResult:
        plan_window = self._ledger.get_plan_window(self.provider_id)
        api_key = os.environ.get("ANTHROPIC_ADMIN_API_KEY", "").strip()
        if not api_key:
            usd, tin, tout, count = self._ledger.summarize_spend(
                provider=self.provider_id, window=window, session_id=session_id
            )
            return ProviderUsageResult(
                provider=self.provider_id,
                configured=count > 0 or plan_window is not None,
                billing_mode="hybrid" if plan_window else "unconfigured",
                spend_usd=usd if count > 0 else None,
                input_tokens=tin if count > 0 else None,
                output_tokens=tout if count > 0 else None,
                plan_window=plan_window,
                window=window,
                note="ANTHROPIC_ADMIN_API_KEY not set; returning local ledger and plan snapshot only.",
            )

        start, end = self._window_range(window)
        payload = await self._http.get_json(
            provider=self.provider_id,
            url="https://api.anthropic.com/v1/organizations/analytics/cost",
            headers={
                "x-api-key": api_key,
                "anthropic-version": "2023-06-01",
                "anthropic-beta": "analytics-usage-cost-2026-08-24",
            },
            params={
                "starting_at": start.isoformat().replace("+00:00", "Z"),
                "ending_at": end.isoformat().replace("+00:00", "Z"),
                "bucket_width": "1d",
            },
        )
        total_usd = _sum_nested_amounts(payload.get("data", []), ("cost_usd", "amount", "total_usd"))
        return ProviderUsageResult(
            provider=self.provider_id,
            configured=True,
            billing_mode="hybrid" if plan_window else "api_dollars",
            spend_usd=round(total_usd, 6),
            plan_window=plan_window,
            window=window,
            note="Live Anthropic organization cost analytics.",
        )


class OpenAIUsageAdapter(UsageAdapter):
    """Queries OpenAI Organization Costs API or local ledger."""

    provider_id = "openai"
    env_var_hint = "OPENAI_ADMIN_API_KEY"
    supports_live_api_dollars = True

    def __init__(self, ledger: UsageLedger, http: HttpJsonClient) -> None:
        super().__init__(ledger)
        self._http = http

    def is_configured(self) -> bool:
        return bool(os.environ.get("OPENAI_ADMIN_API_KEY", "").strip())

    async def fetch_usage(
        self,
        window: UsageWindow,
        session_id: str | None = None,
    ) -> ProviderUsageResult:
        plan_window = self._ledger.get_plan_window(self.provider_id)
        api_key = os.environ.get("OPENAI_ADMIN_API_KEY", "").strip()
        if not api_key:
            usd, tin, tout, count = self._ledger.summarize_spend(
                provider=self.provider_id, window=window, session_id=session_id
            )
            return ProviderUsageResult(
                provider=self.provider_id,
                configured=count > 0 or plan_window is not None,
                billing_mode="hybrid" if plan_window else "unconfigured",
                spend_usd=usd if count > 0 else None,
                input_tokens=tin if count > 0 else None,
                output_tokens=tout if count > 0 else None,
                plan_window=plan_window,
                window=window,
                note="OPENAI_ADMIN_API_KEY not set; returning local ledger and plan snapshot only.",
            )

        start, end = self._window_range(window)
        payload = await self._http.get_json(
            provider=self.provider_id,
            url="https://api.openai.com/v1/organization/costs",
            headers={"Authorization": f"Bearer {api_key}"},
            params={
                "start_time": int(start.timestamp()),
                "end_time": int(end.timestamp()),
                "bucket_width": "1d",
            },
        )
        total_usd = _sum_openai_costs(payload.get("data", []))
        return ProviderUsageResult(
            provider=self.provider_id,
            configured=True,
            billing_mode="hybrid" if plan_window else "api_dollars",
            spend_usd=round(total_usd, 6),
            plan_window=plan_window,
            window=window,
            note="Live OpenAI organization costs.",
        )


class DeepSeekBalanceAdapter(UsageAdapter):
    """Queries DeepSeek /user/balance endpoint and local ledger."""

    provider_id = "deepseek"
    env_var_hint = "DEEPSEEK_API_KEY"
    supports_live_api_dollars = True

    def __init__(self, ledger: UsageLedger, http: HttpJsonClient) -> None:
        super().__init__(ledger)
        self._http = http

    def is_configured(self) -> bool:
        return bool(os.environ.get("DEEPSEEK_API_KEY", "").strip())

    async def fetch_usage(
        self,
        window: UsageWindow,
        session_id: str | None = None,
    ) -> ProviderUsageResult:
        api_key = os.environ.get("DEEPSEEK_API_KEY", "").strip()
        usd, tin, tout, count = self._ledger.summarize_spend(
            provider=self.provider_id, window=window, session_id=session_id
        )
        if not api_key:
            return ProviderUsageResult(
                provider=self.provider_id,
                configured=count > 0,
                billing_mode="api_dollars" if count > 0 else "unconfigured",
                spend_usd=usd if count > 0 else None,
                input_tokens=tin if count > 0 else None,
                output_tokens=tout if count > 0 else None,
                window=window,
                note="DEEPSEEK_API_KEY not set; returning local ledger only.",
            )

        payload = await self._http.get_json(
            provider=self.provider_id,
            url="https://api.deepseek.com/user/balance",
            headers={"Authorization": f"Bearer {api_key}"},
        )
        infos = payload.get("balance_infos") or []
        currency = "USD"
        balance_val: float | None = None
        if isinstance(infos, list) and infos:
            preferred = next(
                (item for item in infos if isinstance(item, dict) and item.get("currency") == "USD"),
                infos[0],
            )
            if isinstance(preferred, dict):
                currency = str(preferred.get("currency", "USD"))
                balance_val = float(preferred.get("total_balance", 0.0))

        return ProviderUsageResult(
            provider=self.provider_id,
            configured=True,
            billing_mode="api_dollars",
            currency=currency,
            balance_usd=round(balance_val, 6) if balance_val is not None else None,
            spend_usd=usd if count > 0 else None,
            input_tokens=tin if count > 0 else None,
            output_tokens=tout if count > 0 else None,
            window=window,
            note="Live DeepSeek account balance.",
        )


class OpenRouterUsageAdapter(UsageAdapter):
    """Queries OpenRouter /api/v1/auth/key (and /credits when management key is set)."""

    provider_id = "openrouter"
    env_var_hint = "OPENROUTER_API_KEY"
    supports_live_api_dollars = True

    def __init__(self, ledger: UsageLedger, http: HttpJsonClient) -> None:
        super().__init__(ledger)
        self._http = http

    def is_configured(self) -> bool:
        return bool(
            os.environ.get("OPENROUTER_API_KEY", "").strip()
            or os.environ.get("OPENROUTER_MANAGEMENT_KEY", "").strip()
        )

    async def fetch_usage(
        self,
        window: UsageWindow,
        session_id: str | None = None,
    ) -> ProviderUsageResult:
        mgmt_key = os.environ.get("OPENROUTER_MANAGEMENT_KEY", "").strip()
        api_key = os.environ.get("OPENROUTER_API_KEY", "").strip()
        if mgmt_key:
            payload = await self._http.get_json(
                provider=self.provider_id,
                url="https://openrouter.ai/api/v1/credits",
                headers={"Authorization": f"Bearer {mgmt_key}"},
            )
            data = payload.get("data", {})
            total_credits = float(data.get("total_credits", 0.0))
            total_usage = float(data.get("total_usage", 0.0))
            return ProviderUsageResult(
                provider=self.provider_id,
                configured=True,
                billing_mode="api_dollars",
                spend_usd=round(total_usage, 6),
                balance_usd=round(max(0.0, total_credits - total_usage), 6),
                limit_usd=round(total_credits, 6),
                window=window,
                note="Live OpenRouter account credits.",
            )

        if api_key:
            payload = await self._http.get_json(
                provider=self.provider_id,
                url="https://openrouter.ai/api/v1/auth/key",
                headers={"Authorization": f"Bearer {api_key}"},
            )
            data = payload.get("data", {})
            usage = float(data.get("usage", 0.0))
            limit_raw = data.get("limit")
            limit_val = float(limit_raw) if limit_raw is not None else None
            balance_val = max(0.0, limit_val - usage) if limit_val is not None else None
            limit_reset_raw = data.get("limit_reset")
            limit_reset = str(limit_reset_raw) if limit_reset_raw is not None else None
            return ProviderUsageResult(
                provider=self.provider_id,
                configured=True,
                billing_mode="api_dollars",
                spend_usd=round(usage, 6),
                balance_usd=round(balance_val, 6) if balance_val is not None else None,
                limit_usd=round(limit_val, 6) if limit_val is not None else None,
                limit_reset=limit_reset,
                window=window,
                note="Live OpenRouter key usage.",
            )

        return ProviderUsageResult(
            provider=self.provider_id,
            configured=False,
            billing_mode="unconfigured",
            window=window,
            note="OPENROUTER_API_KEY not set.",
        )


class LocalLedgerAdapter(UsageAdapter):
    """Tracks local API dollar spend and plan snapshots for Gemini, Jev, and custom models."""

    supports_live_api_dollars = False

    def __init__(
        self,
        provider_id: str,
        ledger: UsageLedger,
        env_var_hint: str = "USAGE_MCP_DATA_DIR",
    ) -> None:
        super().__init__(ledger)
        self.provider_id = provider_id
        self.env_var_hint = env_var_hint

    def is_configured(self) -> bool:
        _, _, _, count = self._ledger.summarize_spend(provider=self.provider_id, window="30d")
        return count > 0 or self._ledger.get_plan_window(self.provider_id) is not None

    async def fetch_usage(
        self,
        window: UsageWindow,
        session_id: str | None = None,
    ) -> ProviderUsageResult:
        usd, tin, tout, count = self._ledger.summarize_spend(
            provider=self.provider_id, window=window, session_id=session_id
        )
        plan_window = self._ledger.get_plan_window(self.provider_id)
        if count == 0 and plan_window is None:
            return ProviderUsageResult(
                provider=self.provider_id,
                configured=False,
                billing_mode="unconfigured",
                window=window,
                note="No local ledger entries or plan-window snapshots recorded yet.",
            )
        mode = "hybrid" if (count > 0 and plan_window) else ("plan_window" if plan_window else "api_dollars")
        return ProviderUsageResult(
            provider=self.provider_id,
            configured=True,
            billing_mode=mode,
            spend_usd=usd if count > 0 else None,
            input_tokens=tin if count > 0 else None,
            output_tokens=tout if count > 0 else None,
            plan_window=plan_window,
            window=window,
            note="Local ledger and plan-window state.",
        )


class AdapterRegistry:
    """Registry mapping provider identifiers to UsageAdapter instances."""

    def __init__(self, adapters: list[UsageAdapter]) -> None:
        self._adapters: dict[str, UsageAdapter] = {a.provider_id: a for a in adapters}

    def get(self, provider_id: str) -> UsageAdapter | None:
        return self._adapters.get(provider_id)

    def all(self) -> list[UsageAdapter]:
        return list(self._adapters.values())


def _sum_nested_amounts(items: Any, keys: tuple[str, ...]) -> float:
    total = 0.0
    if not isinstance(items, list):
        return total
    for item in items:
        if not isinstance(item, dict):
            continue
        for key in keys:
            if key in item and item[key] is not None:
                total += float(item[key])
                break
    return total


def _sum_openai_costs(buckets: Any) -> float:
    total = 0.0
    if not isinstance(buckets, list):
        return total
    for bucket in buckets:
        if not isinstance(bucket, dict):
            continue
        for result in bucket.get("results", []):
            if not isinstance(result, dict):
                continue
            amount = result.get("amount")
            if isinstance(amount, dict) and amount.get("value") is not None:
                total += float(amount["value"])
    return total
