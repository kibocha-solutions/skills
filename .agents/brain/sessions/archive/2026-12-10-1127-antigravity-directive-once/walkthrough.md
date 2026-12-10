# Walkthrough

The Antigravity compliance directive is now injected on the first model call of a turn only.

Payloads with `invocationNum` 0, no `invocationNum`, empty input, and invalid JSON each injected the directive. `invocationNum` 1 and 7 each returned `{}`. The validator passed. `shellcheck` is not installed, so it was not run.
