"""Strict Pydantic input, domain, and output models for usage-mcp."""

from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

ProviderId = Literal[
    "all",
    "anthropic",
    "openai",
    "deepseek",
    "openrouter",
    "gemini",
    "jev",
    "local",
]
ConcreteProviderId = Literal[
    "anthropic",
    "openai",
    "deepseek",
    "openrouter",
    "gemini",
    "jev",
    "local",
]
UsageWindow = Literal["session", "today", "7d", "30d"]
BillingMode = Literal["plan_window", "api_dollars", "hybrid", "unconfigured"]


class UsageGetStatusInput(BaseModel):
    """Input schema for querying usage, balances, and dollar spend."""

    model_config = ConfigDict(extra="forbid")

    provider: ProviderId = Field(
        default="all",
        description=(
            "Target provider to query: 'all' for every configured provider, or one of "
            "'anthropic', 'openai', 'deepseek', 'openrouter', 'gemini', 'jev', 'local'."
        ),
    )
    window: UsageWindow = Field(
        default="today",
        description=(
            "Time window for API dollar aggregation: 'session' (current session_id or today), "
            "'today' (UTC day), '7d' (rolling 7 days), or '30d' (rolling 30 days)."
        ),
    )
    session_id: str | None = Field(
        default=None,
        min_length=1,
        max_length=128,
        pattern=r"^[A-Za-z0-9._:-]+$",
        description="Optional session identifier used when window='session' to filter local ledger spend.",
    )


class UsageRecordSpendInput(BaseModel):
    """Input schema for recording token consumption or direct USD spend."""

    model_config = ConfigDict(extra="forbid")

    provider: ConcreteProviderId = Field(
        ...,
        description="Provider name (e.g. 'gemini', 'anthropic', 'openai', 'deepseek', 'jev', 'local').",
    )
    model: str = Field(
        ...,
        min_length=1,
        max_length=128,
        description="Model identifier used for pricing lookup (e.g. 'gemini-2.5-pro', 'deepseek-chat', 'jev-1').",
    )
    input_tokens: int = Field(
        default=0,
        ge=0,
        le=1_000_000_000,
        description="Non-cached input tokens consumed.",
    )
    cached_input_tokens: int = Field(
        default=0,
        ge=0,
        le=1_000_000_000,
        description="Cached input tokens consumed.",
    )
    output_tokens: int = Field(
        default=0,
        ge=0,
        le=1_000_000_000,
        description="Output tokens generated.",
    )
    cost_usd: float | None = Field(
        default=None,
        ge=0.0,
        le=100_000.0,
        description=(
            "Optional explicit cost in USD. When omitted, cost is computed from the pricing catalog "
            "using input_tokens, cached_input_tokens, and output_tokens."
        ),
    )
    session_id: str | None = Field(
        default=None,
        min_length=1,
        max_length=128,
        pattern=r"^[A-Za-z0-9._:-]+$",
        description="Optional session identifier for grouping spend.",
    )


class UsageSetPlanWindowInput(BaseModel):
    """Input schema for recording a subscription plan-window snapshot."""

    model_config = ConfigDict(extra="forbid")

    provider: ConcreteProviderId = Field(
        ...,
        description="Provider whose subscription plan window is being recorded (e.g. 'gemini', 'anthropic', 'openai').",
    )
    five_hour_used_pct: float | None = Field(
        default=None,
        ge=0.0,
        le=100.0,
        description="Percentage of the 5-hour rolling window consumed (0 to 100).",
    )
    five_hour_reset_at: str | None = Field(
        default=None,
        max_length=64,
        description="ISO-8601 UTC timestamp when the 5-hour window resets (e.g. '2026-12-02T23:00:00Z').",
    )
    weekly_used_pct: float | None = Field(
        default=None,
        ge=0.0,
        le=100.0,
        description="Percentage of the weekly window consumed (0 to 100).",
    )
    weekly_reset_at: str | None = Field(
        default=None,
        max_length=64,
        description="ISO-8601 UTC timestamp when the weekly window resets.",
    )
    source: str = Field(
        default="manual",
        min_length=1,
        max_length=64,
        description="How the snapshot was observed (e.g. 'ui_dashboard', 'cli', 'manual').",
    )

    @field_validator("five_hour_reset_at", "weekly_reset_at")
    @classmethod
    def validate_iso_timestamp(cls, value: str | None) -> str | None:
        if value is None:
            return None
        normalized = value.replace("Z", "+00:00")
        datetime.fromisoformat(normalized)
        return value


class PlanWindowSnapshot(BaseModel):
    """Stored subscription plan-window snapshot."""

    provider: ConcreteProviderId
    five_hour_used_pct: float | None = None
    five_hour_reset_at: str | None = None
    weekly_used_pct: float | None = None
    weekly_reset_at: str | None = None
    source: str
    updated_at: str


class ProviderUsageResult(BaseModel):
    """Normalized usage and dollar-spend status for one provider."""

    provider: str
    configured: bool
    billing_mode: BillingMode
    currency: str = "USD"
    spend_usd: float | None = None
    balance_usd: float | None = None
    limit_usd: float | None = None
    input_tokens: int | None = None
    output_tokens: int | None = None
    plan_window: PlanWindowSnapshot | None = None
    limit_reset: str | None = None
    window: UsageWindow
    note: str | None = None
    error: str | None = None


class ProviderCapability(BaseModel):
    """Configuration and capability summary for one provider."""

    provider: str
    configured: bool
    billing_mode: BillingMode
    env_var_hint: str
    supports_live_api_dollars: bool
    supports_local_ledger: bool


class UsageError(Exception):
    """Base domain error translated to safe MCP tool error results."""

    def __init__(self, operation: str, safe_cause: str, corrective_action: str) -> None:
        super().__init__(safe_cause)
        self.operation = operation
        self.safe_cause = safe_cause
        self.corrective_action = corrective_action


class ConfigurationError(UsageError):
    """Raised when required credentials or paths are missing or invalid."""


class UpstreamApiError(UsageError):
    """Raised when an upstream provider billing API fails or returns invalid data."""


class ValidationError(UsageError):
    """Raised when caller inputs violate domain constraints."""
