"""Model pricing catalog in USD per 1,000,000 tokens."""

from __future__ import annotations

import json
import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ModelRate:
    """Per-million-token USD pricing for a model."""

    input_per_1m: float
    cached_input_per_1m: float
    output_per_1m: float


# Default list rates (USD per 1M tokens); override via USAGE_MCP_PRICING_PATH.
DEFAULT_RATES: dict[str, ModelRate] = {
    "gemini-2.5-pro": ModelRate(1.25, 0.31, 10.00),
    "gemini-2.5-flash": ModelRate(0.15, 0.0375, 0.60),
    "gemini-2.5-flash-lite": ModelRate(0.075, 0.01875, 0.30),
    "claude-sonnet-4": ModelRate(3.00, 0.30, 15.00),
    "claude-opus-4": ModelRate(15.00, 1.50, 75.00),
    "gpt-4.1": ModelRate(2.00, 0.50, 8.00),
    "gpt-4.1-mini": ModelRate(0.40, 0.10, 1.60),
    "o3": ModelRate(2.00, 0.50, 8.00),
    "deepseek-chat": ModelRate(0.27, 0.07, 1.10),
    "deepseek-reasoner": ModelRate(0.55, 0.14, 2.19),
    "jev-1": ModelRate(0.50, 0.125, 1.50),
}

FALLBACK_RATE = ModelRate(1.00, 0.25, 3.00)


class PricingCatalog:
    """Resolves token pricing with optional user-supplied JSON overrides."""

    def __init__(self, pricing_path: Path | None = None) -> None:
        self._rates: dict[str, ModelRate] = dict(DEFAULT_RATES)
        resolved = pricing_path or self._env_pricing_path()
        if resolved is not None and resolved.is_file():
            self._load_overrides(resolved)

    @staticmethod
    def _env_pricing_path() -> Path | None:
        raw = os.environ.get("USAGE_MCP_PRICING_PATH", "").strip()
        return Path(raw).expanduser() if raw else None

    def _load_overrides(self, path: Path) -> None:
        payload = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            return
        for model_name, entry in payload.items():
            if not isinstance(entry, dict):
                continue
            self._rates[model_name.lower()] = ModelRate(
                input_per_1m=float(entry.get("input_per_1m", FALLBACK_RATE.input_per_1m)),
                cached_input_per_1m=float(
                    entry.get("cached_input_per_1m", FALLBACK_RATE.cached_input_per_1m)
                ),
                output_per_1m=float(entry.get("output_per_1m", FALLBACK_RATE.output_per_1m)),
            )

    def rate_for(self, model: str) -> tuple[ModelRate, bool]:
        """Return (rate, is_exact_match) for a model name."""
        key = model.strip().lower()
        if key in self._rates:
            return self._rates[key], True
        for known, rate in self._rates.items():
            if key.startswith(known):
                return rate, True
        return FALLBACK_RATE, False

    def compute_cost_usd(
        self,
        model: str,
        input_tokens: int,
        cached_input_tokens: int,
        output_tokens: int,
    ) -> tuple[float, bool]:
        """Compute USD cost for token counts and return (cost_usd, used_known_rate)."""
        rate, known = self.rate_for(model)
        cost = (
            (input_tokens / 1_000_000.0) * rate.input_per_1m
            + (cached_input_tokens / 1_000_000.0) * rate.cached_input_per_1m
            + (output_tokens / 1_000_000.0) * rate.output_per_1m
        )
        return round(cost, 6), known
