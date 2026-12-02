"""Persistent JSONL spend ledger and plan-window snapshot store."""

from __future__ import annotations

import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from usage_mcp.models import ConcreteProviderId, PlanWindowSnapshot, UsageWindow


def default_data_dir() -> Path:
    """Return the configured or default directory for usage-mcp local state."""
    raw = os.environ.get("USAGE_MCP_DATA_DIR", "").strip()
    if raw:
        return Path(raw).expanduser().resolve()
    return (Path.home() / ".agents" / "usage-mcp").resolve()


class UsageLedger:
    """Encapsulates atomic local persistence for spend events and plan snapshots."""

    def __init__(self, data_dir: Path | None = None) -> None:
        self._data_dir = (data_dir or default_data_dir()).resolve()
        self._ledger_path = self._data_dir / "spend_ledger.jsonl"
        self._windows_path = self._data_dir / "plan_windows.json"

    def _ensure_dir(self) -> None:
        self._data_dir.mkdir(parents=True, exist_ok=True)

    def append_spend(
        self,
        *,
        provider: ConcreteProviderId,
        model: str,
        input_tokens: int,
        cached_input_tokens: int,
        output_tokens: int,
        cost_usd: float,
        session_id: str | None,
    ) -> dict[str, Any]:
        """Append a spend event to the JSONL ledger and return the stored record."""
        self._ensure_dir()
        record = {
            "timestamp": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
            "provider": provider,
            "model": model,
            "input_tokens": input_tokens,
            "cached_input_tokens": cached_input_tokens,
            "output_tokens": output_tokens,
            "cost_usd": round(cost_usd, 6),
            "session_id": session_id,
        }
        with self._ledger_path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, separators=(",", ":")) + "\n")
        return record

    def summarize_spend(
        self,
        *,
        provider: str | None,
        window: UsageWindow,
        session_id: str | None = None,
    ) -> tuple[float, int, int, int]:
        """Return (total_usd, input_tokens, output_tokens, entry_count) for a window."""
        if not self._ledger_path.is_file():
            return 0.0, 0, 0, 0

        cutoff = self._window_cutoff(window)
        total_usd = 0.0
        total_in = 0
        total_out = 0
        count = 0

        for line in self._ledger_path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError:
                continue
            if provider and provider != "local" and row.get("provider") != provider:
                continue
            if window == "session" and session_id and row.get("session_id") != session_id:
                continue
            ts_raw = row.get("timestamp", "")
            try:
                ts = datetime.fromisoformat(ts_raw.replace("Z", "+00:00"))
            except ValueError:
                continue
            if ts < cutoff:
                continue
            total_usd += float(row.get("cost_usd", 0.0))
            total_in += int(row.get("input_tokens", 0)) + int(row.get("cached_input_tokens", 0))
            total_out += int(row.get("output_tokens", 0))
            count += 1

        return round(total_usd, 6), total_in, total_out, count

    def save_plan_window(self, snapshot: PlanWindowSnapshot) -> None:
        """Persist or update a provider's subscription plan-window snapshot."""
        self._ensure_dir()
        all_windows = self._load_all_windows()
        all_windows[snapshot.provider] = snapshot.model_dump()
        tmp_path = self._windows_path.with_suffix(".tmp")
        tmp_path.write_text(json.dumps(all_windows, indent=2) + "\n", encoding="utf-8")
        tmp_path.replace(self._windows_path)

    def get_plan_window(self, provider: str) -> PlanWindowSnapshot | None:
        """Return the latest stored plan-window snapshot for a provider, if any."""
        all_windows = self._load_all_windows()
        raw = all_windows.get(provider)
        if not isinstance(raw, dict):
            return None
        return PlanWindowSnapshot.model_validate(raw)

    def _load_all_windows(self) -> dict[str, Any]:
        if not self._windows_path.is_file():
            return {}
        try:
            data = json.loads(self._windows_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return {}
        return data if isinstance(data, dict) else {}

    @staticmethod
    def _window_cutoff(window: UsageWindow) -> datetime:
        now = datetime.now(timezone.utc)
        if window in ("today", "session"):
            return now.replace(hour=0, minute=0, second=0, microsecond=0)
        if window == "7d":
            return now - timedelta(days=7)
        return now - timedelta(days=30)
