"""Domain service orchestrating usage queries, spend recording, and snapshots."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from usage_mcp.adapters import (
    AdapterRegistry,
    AnthropicUsageAdapter,
    DeepSeekBalanceAdapter,
    HttpJsonClient,
    LocalLedgerAdapter,
    OpenAIUsageAdapter,
    OpenRouterUsageAdapter,
)
from usage_mcp.ledger import UsageLedger
from usage_mcp.models import (
    PlanWindowSnapshot,
    ProviderCapability,
    ProviderUsageResult,
    UsageError,
    UsageGetStatusInput,
    UsageRecordSpendInput,
    UsageSetPlanWindowInput,
    ValidationError,
)
from usage_mcp.pricing import PricingCatalog


class UsageService:
    """Provider-neutral domain service separated from MCP transport handlers."""

    def __init__(
        self,
        ledger: UsageLedger | None = None,
        pricing: PricingCatalog | None = None,
        http_client: HttpJsonClient | None = None,
    ) -> None:
        self._ledger = ledger or UsageLedger()
        self._pricing = pricing or PricingCatalog()
        http = http_client or HttpJsonClient()
        self._registry = AdapterRegistry(
            [
                AnthropicUsageAdapter(self._ledger, http),
                OpenAIUsageAdapter(self._ledger, http),
                DeepSeekBalanceAdapter(self._ledger, http),
                OpenRouterUsageAdapter(self._ledger, http),
                LocalLedgerAdapter("gemini", self._ledger),
                LocalLedgerAdapter("jev", self._ledger),
                LocalLedgerAdapter("local", self._ledger),
            ]
        )

    async def get_status(self, params: UsageGetStatusInput) -> list[ProviderUsageResult]:
        """Query usage and dollar spend for one provider or all configured providers."""
        if params.provider == "all":
            results: list[ProviderUsageResult] = []
            for adapter in self._registry.all():
                if not adapter.is_configured():
                    continue
                try:
                    results.append(await adapter.fetch_usage(params.window, params.session_id))
                except UsageError as exc:
                    results.append(
                        ProviderUsageResult(
                            provider=adapter.provider_id,
                            configured=True,
                            billing_mode="api_dollars",
                            window=params.window,
                            error=f"{exc.safe_cause} {exc.corrective_action}",
                        )
                    )
            return results

        adapter = self._registry.get(params.provider)
        if adapter is None:
            raise ValidationError(
                operation="usage_get_status",
                safe_cause=f"Unknown provider '{params.provider}'.",
                corrective_action="Call usage_list_providers to inspect supported provider names.",
            )
        return [await adapter.fetch_usage(params.window, params.session_id)]

    def record_spend(self, params: UsageRecordSpendInput) -> dict[str, Any]:
        """Record token usage or explicit USD spend into the local ledger."""
        if params.cost_usd is None and (
            params.input_tokens == 0
            and params.cached_input_tokens == 0
            and params.output_tokens == 0
        ):
            raise ValidationError(
                operation="usage_record_spend",
                safe_cause="Both token counts and cost_usd are zero or omitted.",
                corrective_action="Provide positive token counts or an explicit cost_usd value.",
            )

        used_known_rate = True
        if params.cost_usd is not None:
            cost_usd = float(params.cost_usd)
        else:
            cost_usd, used_known_rate = self._pricing.compute_cost_usd(
                model=params.model,
                input_tokens=params.input_tokens,
                cached_input_tokens=params.cached_input_tokens,
                output_tokens=params.output_tokens,
            )

        record = self._ledger.append_spend(
            provider=params.provider,
            model=params.model,
            input_tokens=params.input_tokens,
            cached_input_tokens=params.cached_input_tokens,
            output_tokens=params.output_tokens,
            cost_usd=cost_usd,
            session_id=params.session_id,
        )
        today_usd, _, _, _ = self._ledger.summarize_spend(
            provider=params.provider, window="today"
        )
        session_usd, _, _, _ = self._ledger.summarize_spend(
            provider=params.provider, window="session", session_id=params.session_id
        )
        return {
            "recorded": record,
            "used_known_rate": used_known_rate,
            "provider_today_usd": today_usd,
            "provider_session_usd": session_usd,
        }

    def set_plan_window(self, params: UsageSetPlanWindowInput) -> PlanWindowSnapshot:
        """Persist a subscription plan-window snapshot for a provider."""
        if params.five_hour_used_pct is None and params.weekly_used_pct is None:
            raise ValidationError(
                operation="usage_set_plan_window",
                safe_cause="Neither five_hour_used_pct nor weekly_used_pct was provided.",
                corrective_action="Supply at least one percentage between 0 and 100.",
            )
        snapshot = PlanWindowSnapshot(
            provider=params.provider,
            five_hour_used_pct=params.five_hour_used_pct,
            five_hour_reset_at=params.five_hour_reset_at,
            weekly_used_pct=params.weekly_used_pct,
            weekly_reset_at=params.weekly_reset_at,
            source=params.source,
            updated_at=datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        )
        self._ledger.save_plan_window(snapshot)
        return snapshot

    def list_providers(self) -> list[ProviderCapability]:
        """Return capability and configuration status for all supported providers."""
        return [adapter.capability() for adapter in self._registry.all()]
