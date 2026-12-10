#!/usr/bin/env bash
set -euo pipefail
payload=""
[ -t 0 ] || payload="$(cat 2>/dev/null || true)"

# PreInvocation fires before every model call; inject only on the first call of a turn.
# A missing or unreadable invocationNum counts as the first call.
invocation="$(printf '%s' "$payload" | python3 -c 'import json,sys; print(int(json.load(sys.stdin).get("invocationNum", 0)))' 2>/dev/null || echo 0)"
if [ "$invocation" != "0" ]; then
  echo '{}'
  exit 0
fi

# shellcheck source=directive.sh
. "$(dirname "${BASH_SOURCE[0]}")/directive.sh"

# shellcheck disable=SC2088 # literal tilde shown to the agent
print_directive "GEMINI ANTIGRAVITY" "~/.gemini/GEMINI.md, the repository GEMINI.md and AGENTS.md," "GEMINI.md or AGENTS.md" \
  | python3 -c 'import json,sys; print(json.dumps({"injectSteps": [{"systemMessage": {"systemMessage": sys.stdin.read().rstrip()}}]}))'
