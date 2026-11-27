# Memory Index

Compact Tier-2 routing index (<= 150 lines). Read full Tier-3 files only when the active task matches their scope or trigger.

## Active Rulings

| ID | Scope | One-Line Ruling | File |
| :--- | :--- | :--- | :--- |
| `R-001` | `AGENTS.md`, `coordinator` | Keep `AGENTS.md` < 2,500 words, preserve §§3-11 numbering, route thresholds and `60m`/`30m` heartbeat to `coordinator` | [R-001](rulings/R-001-agents-md-limits.md) |
| `R-002` | `ci-cd`, `git`, multi-repo | Use one predominant scope and <= 72-word prose body per durable commit; enumerate targets before batch multi-repo actions | [R-002](rulings/R-002-commit-and-destructive-discipline.md) |
| `R-003` | `documentation`, `wrs` | Use one local key in Bitwarden/1Password with 21-day rotation and no TOTP for `wrs`; do not re-add factors without asking | [R-003](rulings/R-003-wrs-dev-gate.md) |

## Project Memory

| Topic | Trigger / When to Read | Verified | File |
| :--- | :--- | :--- | :--- |
| Deployment workflow | Publishing repo changes, sparse checkouts across `~/.<tool>/skills`, or `bootstrap` alignment | 2026-11-18 | [skills-repo-deployment-workflow](memory/skills-repo-deployment-workflow.md) |
| Antigravity MCP setup | Inspecting or updating `graphify-mcp` paths across workstation hosts | 2026-11-18 | [gemini-antigravity-mcp-registration](memory/gemini-antigravity-mcp-registration.md) |
| Interface design ecosystem | Working on `interface-design`, `web-design`, `mobile-app-design`, or MCP onboarding | 2026-11-18 | [interface-design-ecosystem](memory/interface-design-ecosystem.md) |
