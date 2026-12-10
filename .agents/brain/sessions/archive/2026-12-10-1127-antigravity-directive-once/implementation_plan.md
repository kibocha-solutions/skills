# Implementation plan

1. [MODIFY] `bootstrap/scripts/enforce-gemini-rules.sh`: read the hook payload and exit with `{}` when `invocationNum` is not 0. An unreadable payload injects the directive, so a format change cannot silently disable it.

```bash
invocation="$(printf '%s' "$payload" | python3 -c 'import json,sys; print(int(json.load(sys.stdin).get("invocationNum", 0)))' 2>/dev/null || echo 0)"
```

2. [MODIFY] `bootstrap/references/hook-registration.md`: state this behaviour.

## Verification

Pipe six payload forms through the script, run `tools/validate-all.sh`, then run one live `agy` prompt that uses a tool and count the injected copies.
