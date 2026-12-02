# Tasks
## State: DONE (Implemented universal usage-mcp server, tests, and coordinator skill instructions)
## Phase 1: Orient & Setup
- [x] Read governing skills (`graphify`, `steward`, `maestro`, `mcp-builder`, `core-engineering`, `skill-creator`, `documentation`, `coordinator`)
- [x] Research native usage exposure & API cost/balance endpoints across Claude, ChatGPT/Codex, Gemini, DeepSeek, OpenRouter
- [x] Verify `mcp==2.3.0` SDK signatures in Steward-managed venv
- [x] Create Maestro session and checkpoint branch

## Phase 2: Implement Universal `usage-mcp` Server
- [x] Create `pyproject.toml` and `src/usage_mcp/` modules (`models.py`, `pricing.py`, `ledger.py`, `adapters.py`, `service.py`, `server.py`)
- [x] Write comprehensive `tests/test_usage_mcp.py`
- [x] Run `pytest`, `compileall`, and stdio smoke test

## Phase 3: Update Skill Instructions & Documentation
- [x] Create `coordinator/references/usage-mcp-guide.md`
- [x] Update `coordinator/references/heartbeat-and-wake.md` Section 7
- [x] Update `coordinator/SKILL.md` Section 4.8

## Phase 4: Verify & Clean Up
- [x] Re-read all modified/created Markdown files in full
- [x] Run `tools/validate-all.sh`
- [x] Run `graphify update .`
- [x] Run `steward.py check` and resolve findings
