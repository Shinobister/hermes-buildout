# Known Issues

## Security

### 1. Hardcoded Telegram Token in tg_notify.py
**File**: `~/Documents/tg_notify.py`
**Issue**: Bot token is hardcoded in the script source. If this file is ever committed to a public repo, the token is compromised.
**Mitigation**: File is outside the repo and covered by `.gitignore`. Still, should be migrated to env var pattern.
**Recommended Fix**: Replace hardcoded values with `os.getenv("TELEGRAM_BOT_TOKEN")` and `os.getenv("TELEGRAM_CHAT_ID")`.

### 2. Exposed Ports — No Authentication
**Services affected**: Redis (:6379), Postgres (:5432)
**Issue**: Both services are exposed on localhost without authentication. Any process on the host can connect directly.
**Risk**: Low for a local dev lab. Medium if the machine is on a shared network.
**Recommended Fix**: Add `requirepass` to Redis, set `POSTGRES_PASSWORD` to a non-dev value, and bind to 127.0.0.1 only.

## Infrastructure

### 3. Cache Directory Grows Unbounded
**Location**: `04_cache_system/response_cache/`
**Issue**: Each cache write creates a new JSON file. No eviction policy (TTL, LRU, or size cap).
**Impact**: Will eventually consume disk space. Manual cleanup required.
**Recommended Fix**: Implement TTL-based eviction or size-based LRU in `cache.py`.

### 4. Hermes Not on Local Windows PATH
**Status**: PARTIALLY_BLOCKED_ON_AGX_ONLY
**Issue**: Hermes agent is installed on AGX (10.0.4.69) but not on the local Windows machine. Local detection falls back to AGX SSH check.
**Impact**: Some Hermes-dependent workflows require AGX access.
**Recommended Fix**: Install Hermes on Windows via `pip install hermes-agent` or add to PATH.

### 5. Docker Compose Postgres Password is Hardcoded
**File**: `01_docker_foundation/compose/docker-compose.yml`
**Issue**: `POSTGRES_PASSWORD=hermes_dev_only_change_me` is set directly in the compose file.
**Risk**: Low for local dev. Change before any production or shared use.
**Recommended Fix**: Use `.env` file referenced in compose.

## Operations

### 6. Docker Requires Manual Start After Reboot
**Issue**: Docker Desktop does not auto-start on Windows boot (WSL2 backend requires manual start).
**Impact**: After PC restart, Docker commands fail until Docker Desktop is launched.
**Workaround**: Add Docker Desktop to Windows Startup, or run manually after boot.

### 7. Telegram Notify Has Two Code Paths
**Issue**: Two notification mechanisms exist — `tg_notify.py` (hardcoded token, live) and `telegram_notify.py` (env vars, dry-run fallback). Creates confusion about which to use.
**Recommended Fix**: Migrate `tg_notify.py` features into env-var pattern and consolidate into a single script.
