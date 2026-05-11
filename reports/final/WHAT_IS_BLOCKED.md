# What Is Blocked

## Blocked Items

### 1. Docker Daemon Not Running (Phase 1)
**Status**: ⏳ Docker Desktop v29.4.2 installed, daemon not yet initialized
**Impact**: Phase 1 health checks, docker compose config validation, and all Docker-dependent benchmarks cannot execute
**Resolution**: PC restart required — Docker Desktop will auto-start with WSL2 backend. After restart, run `docker compose config` and Phase 1 health checks.
**Note**: Daemon configured for TCP on :2375. Git-bash PATH and DOCKER_HOST set in ~/.bashrc.

### 2. Hermes Agent Not Installed (Phase 8)
**Status**: ⛔ BLOCKED_HERMES_NOT_INSTALLED
**Impact**: The Hermes detection script finds no `hermes` or `hermes-agent` on PATH. No integration possible.
**Resolution**: Install the Hermes agent CLI package. After installation, re-run `python 08_hermes_integration/detect/detect_hermes.py`.

### 3. Ollama Endpoint Offline (Phase 12)
**Status**: ⛔ BLOCKED_OR_OFFLINE
**Impact**: Ollama probe at `http://localhost:11439/api/tags` returned connection refused. The AGX at `10.0.4.69` runs Qwen 3:6b but is not reachable from this host.
**Resolution**: Either start Ollama on localhost, or configure OLLAMA_BASE_URL in environment to point to the AGX. Verify network connectivity to 10.0.4.x subnet.

### 4. Telegram Env Vars Not Set (Phase 6)
**Status**: ⚠️ Non-critical
**Impact**: The project's `telegram_notify.py` uses environment variables (TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID) which are not set. Falls back to dry-run mode.
**Resolution**: Set env vars in ~/.bashrc or ~/.secrets. Note: live sends already work via the hardcoded `tg_notify.py` script.

### 5. Docker Benchmarks Not Run (Phase 11)
**Status**: ⚠️ Deferred
**Impact**: Docker-specific benchmarks were skipped pending daemon availability.
**Resolution**: After Docker daemon is running, run `python 11_benchmarks/runner/run_benchmarks.py` to include Docker benchmarks.

## Not Blocked (Addressed)
- ~~Sandbox mount check failure~~ — ✅ Fixed false positive in `/:/` pattern detection
- ~~GitHub push pending~~ — ✅ Pushed to Shinobister/hermes-buildout
- ~~Telegram not working~~ — ✅ Live sends operational via tg_notify.py
