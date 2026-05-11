# What Is Blocked

## Current State

All external service blocks have been resolved or documented. The buildout is fully operational with the following status:

### 1. Hermes Agent — Not on Local Windows PATH
**Status**: 🔶 PARTIALLY_BLOCKED_ON_AGX_ONLY
**Detail**: Hermes agent (NousResearch) is installed on AGX (10.0.4.69) at `~/.local/bin/hermes` with 87 bundled skills. Not on local Windows PATH, so local detection shows PARTIALLY_BLOCKED.
**Impact**: Local Hermes detection returns PARTIALLY_BLOCKED_ON_AGX_ONLY. Router can delegate to AGX where Hermes is available.
**Resolution**: Install Hermes on Windows PATH, or continue using AGX-based delegation.

### 2. Telegram Env Vars Not Set
**Status**: ⚠️ Non-critical
**Detail**: `telegram_notify.py` uses TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID env vars — not set in shell. Falls back to dry-run logging.
**Workaround**: Live sends work via `tg_notify.py` (hardcoded token). Recommend migrating to env var pattern.

### 3. Gmail API — Mock Only
**Status**: ⚠️ Non-critical
**Detail**: Gmail MCP confirmed as draft-only. Mock draft works at `10_mcp_gmail/mock_tests/mock_draft_output.json`. Live API requires OAuth credentials.
**Resolution**: Configure Gmail API OAuth credentials to enable live draft creation.

### 4. Cache Directory — No Eviction Policy
**Status**: 📝 Known issue
**Detail**: `04_cache_system/response_cache/` grows unbounded as JSON files accumulate. No TTL or LRU eviction.
**Resolution**: Implement cache eviction (TTL-based or size-based).

## Resolved Blockers

- ~~Docker daemon~~ — ✅ Running on WSL2 backend, TCP :2375 active, 4/4 containers healthy
- ~~Ollama localhost:11439~~ — ✅ Resolved via AGX at 10.0.4.69:11434 (19 models, including qwen3-coder-next 51GB)
- ~~Hermes not installed anywhere~~ — ✅ Installed on AGX at ~/.local/bin/hermes (87 skills)
- ~~Docker benchmarks skipped~~ — ✅ 6/6 PASS (all sub-200ms)
- ~~Sandbox mount false positive~~ — ✅ Fixed `/:/` pattern detection
- ~~Git push blocked~~ — ✅ No-popup push configured and working
