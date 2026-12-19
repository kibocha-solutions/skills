#!/usr/bin/env bash
set -euo pipefail
[ -t 0 ] || cat >/dev/null 2>&1 || true

# All seven rules from directive.sh are already present in AGENTS.md (and the
# graphify block in ~/.codex/AGENTS.md). Emit a one-line SessionStart reminder
# as additionalContext instead of a noisy top-level systemMessage.
REMINDER='Obey ~/.codex/AGENTS.md, the repository AGENTS.md, and every applicable canonical SKILL.md in full; use graphify first when graphify-out/graph.json exists, follow steward/SKILL.md, and verify against the AGENTS.md pre-completion checklist before finishing.'
REMINDER="$REMINDER" python3 -c 'import json, os; print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": os.environ["REMINDER"]}}))'
