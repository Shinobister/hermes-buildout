# HANDOFF.md

## What Was Built

Hermes Buildout 01 — a 14-phase implementation of a working Claude Code agent lab on Windows 10 IoT Enterprise (git-bash/MINGW64).

### Infrastructure
| Component | Location | Status |
|-----------|----------|--------|
| Docker Foundation | `01_docker_foundation/compose/` | ✅ v29.4.2, 4/4 containers healthy |
| Runtime CLI | `02_runtime_cli/src/hermes_buildout_cli.py` | ✅ 7 subcommands |
| SQLite Memory | `03_memory_system/sqlite/memory.py` | ✅ facts table, search, compaction |
| Prompt Cache | `04_cache_system/prompt_cache/cache.py` | ✅ SHA256 key-based JSON store |
| Model Router | `05_model_router/router_src/router.py` | ✅ 4-category deterministic routing |
| Telegram Notify | `06_telegram_control/bot_src/telegram_notify.py` | ✅ Live + dry-run (tg_notify.py) |
| GitHub Backup | `07_github_backup/scripts/` | ✅ Remote at Shinobister/hermes-buildout |
| Hermes Detection | `08_hermes_integration/detect/detect_hermes.py` | ✅ On AGX (10.0.4.69), not on Windows PATH |
| Playwright MCP | `09_mcp_playwright/browser_tests/` | ✅ Package present |
| Gmail MCP | `10_mcp_gmail/mock_tests/mock_draft.py` | ✅ Mock draft |
| Benchmarks | `11_benchmarks/runner/run_benchmarks.py` | ✅ 6 benchmarks PASS |
| AGX Bridge | `12_agx_bridge/ollama_probe/probe_ollama.py` | ✅ Connected (19 models) |
| Security Recovery | `13_security_recovery/sandbox_checks/` | ✅ Mount check PASS |
| Final Integration | `14_final_integration/all_tests/run_all_validations.py` | ✅ All 6 tests PASS |

## What Works
- All Python-based infrastructure (CLI, memory, cache, router, benchmarks, mock apps)
- Final validation: all 6 tests returncode 0
- Telegram live sends via tg_notify.py (message_ids: 101-114)
- GitHub remote configured, no-popup git push
- Secret scan: no secrets detected
- Docker 4/4 containers healthy, cross-container DNS working (172.28.0.0/16)
- AGX Ollama bridge: 19 models reachable at 10.0.4.69:11434
- Docker benchmarks: 6/6 PASS (all sub-200ms)
- Git credential helper configured for silent push/pull

## What Is Blocked
1. ~~**Docker daemon** — resolved (WSL2 backend, TCP :2375 active)~~ ✅
2. **Hermes agent** — not on local Windows PATH, but installed on AGX (10.0.4.69) via SSH at ~/.local/bin/hermes. Detection now returns PARTIALLY_BLOCKED_ON_AGX_ONLY.
3. ~~**Ollama localhost** — resolved (AGX at 10.0.4.69 reachable)~~ ✅
4. ~~**Docker benchmarks** — resolved (6/6 PASS)~~ ✅

## Commands to Run

### Docker
```bash
docker ps
docker compose -f 01_docker_foundation/compose/docker-compose.yml config
python 01_docker_foundation/healthchecks/check_docker.py
```

### Validation
```bash
python 14_final_integration/all_tests/run_all_validations.py
```

### AGX Connection
```bash
ssh shino@10.0.4.69
curl http://10.0.4.69:11434/api/tags
```

### Benchmarks
```bash
python 11_benchmarks/docker/benchmark_docker.py
python 11_benchmarks/runner/run_benchmarks.py
```

### Git Checkpoint
```bash
git commit -m "Phase checkpoint"
git push
```

## Validation Summary
- structure: ✅ PASS
- references: ✅ PASS
- cli_health: ✅ PASS
- router: ✅ PASS
- secret_scan: ✅ PASS
- sandbox_mounts: ✅ PASS
- docker_benchmarks: ✅ 6/6 PASS

## Configuration Reference

### Network
- Docker subnet: 172.28.0.0/16
- Redis: localhost:6379 / container: redis-cache
- Postgres: localhost:5432 / container: postgres-pgvector
- Docker TCP: localhost:2375
- AGX Ollama: 10.0.4.69:11434 (direct HTTP)

### Credentials (stored externally)
- `~/.secrets` — API keys (Telegram, DeepSeek, Gmail, etc.)
- `~/.bashrc` — Docker PATH + DOCKER_HOST, AGX SSH
- `~/.git-credentials` — GitHub token for no-popup auth
- `~/Documents/tg_notify.py` — legacy Telegram script (migrate to env vars recommended)

## Known Issues
- The `tg_notify.py` at `/c/Users/Don/Documents/tg_notify.py` has hardcoded tokens — migrate to env var pattern
- Redis and Postgres ports are exposed without authentication
- Cache directory grows unbounded — no eviction policy yet
- Hermes agent install on AGX is in progress
