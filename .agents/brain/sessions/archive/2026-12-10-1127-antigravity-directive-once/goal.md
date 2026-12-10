# Goal: Add the Antigravity compliance directive once per user message

## The user's request

> okay then. make the fix.

This accepted the proposal to change `enforce-gemini-rules.sh`, push, and re-sync.

## Problem

Antigravity runs `PreInvocation` before every model call, and the script injected the full directive each time. The conversation `816f4c6b` held 2 user messages and 5 copies of the directive. Claude Code adds its directive once per message.

## Success criteria

1. A payload with `invocationNum` 0, or without it, injects the directive.
2. A payload with a later `invocationNum` returns `{}`.
3. The change is pushed and present in the three skill mirrors.
