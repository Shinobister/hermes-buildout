# Build Memory

## Project

Hermes Buildout 01 — A 14-phase implementation of a working Claude Code agent lab on Windows 10 IoT Enterprise (git-bash/MINGW64).

## Phase 0 — Execution Skeleton

Status: COMPLETED

### Completed
- 0.01: Structure validation — PASS
- 0.02: Reference validation — PASS
- 0.03-0.07: Status updates, memory init, Telegram dry-run, git init

### Validation Artifacts
- `validation/reports/structure_validation.md`
- `validation/reports/reference_validation.md`

### Notes
- Git initialized on `main` branch with initial commit (8d2f9d4)
- GitHub remote origin set to `https://github.com/Shinobister/hermes-buildout.git`
- Telegram bot (@BishClaudeBot) configured and tested
- DeepSeek V4 Flash is primary model via api.deepseek.com/v1

## Phase 1 — Docker Foundation

Status: COMPLETED

### Completed
- 1.01-1.03: Docker Compose with 4 services (sandbox-shell, validation-runner, redis-cache, postgres-pgvector)
- Custom bridge network `compose_hermes_lab_net` on 172.28.0.0/16 with DNS 8.8.8.8/1.1.1.1
- C drive mounted read-only for full repo access
- Ports: Redis 6379, Postgres 5432, Docker TCP 2375
- Daemon confirmed working via TCP with WSL2 backend
- Docker Desktop v29.4.2 with all 4 containers healthy
- Cross-container connectivity verified (Redis PONG, Postgres queries, DNS resolution)
- Git credential store configured to avoid Windows popup
- DOCKER_SETUP.md created with comprehensive setup guide

## Phase 2 — Runtime CLI

Status: COMPLETED

### Completed
- All 7 CLI subcommands validated: status, health, memory-write, memory-read, route-dry-run, telegram-dry-run, cache-stats

## Phase 3 — Memory System (SQLite)

Status: COMPLETED

### Completed
- SQLite facts table with ts/category/content columns
- add_fact(), list_facts(), search_memory.py, compact_memory.py
- Database: `03_memory_system/sqlite/memory.db`

## Phase 4 — Cache System

Status: COMPLETED

### Completed
- SHA256 key generation from prompt text
- JSON file storage in `04_cache_system/response_cache/`
- put(), get(), stats() methods

## Phase 5 — Model Router

Status: COMPLETED

### Completed
- Deterministic routing: simple→ollama_local_small, code→deepseek_coder, architecture→claude_reasoning, fallback→fallback_default
- RouteDecision dataclass with task/model/reason/timestamp

## Phase 6 — Telegram Control

Status: COMPLETED

### Completed
- Live sends via tg_notify.py (message_ids: 101, 103, 109)
- Bot: @BishClaudeBot (chat_id: 5700877506)
- Dry-run fallback when env vars not set

## Phase 7 — GitHub Backup

Status: COMPLETED

### Completed
- Secret scan PASS
- Remote at Shinobister/hermes-buildout
- Initial commit pushed

## Phase 8 — Hermes Integration

Status: PARTIALLY_COMPLETED

### Completed
- Hermes agent installed on AGX (10.0.4.69) at ~/.local/bin/hermes via NousResearch official install script
- 87 bundled skills synced
- Detection script updated to check AGX via SSH: returns PARTIALLY_BLOCKED_ON_AGX_ONLY
- Router can delegate to AGX where Hermes is available

### Remaining
- Local Windows PATH install still needed for fully unblocked status

## Phase 9 — Playwright MCP

Status: COMPLETED

### Completed
- Playwright package present
- Smoke test PASS

## Phase 10 — Gmail MCP

Status: COMPLETED (mock only)

### Completed
- Mock draft at `10_mcp_gmail/mock_tests/mock_draft_output.json`
- Draft-only policy documented

## Phase 11 — Benchmarks

Status: COMPLETED

### Completed
- Structure benchmark: PASS
- References benchmark: PASS
- CLI health benchmark: PASS
- Router benchmark: PASS

## Phase 12 — AGX Bridge

Status: COMPLETED

### Completed
- Ollama 0.22.1 on AGX (NVIDIA Orin, 61GB RAM, Ubuntu 22.04 aarch64)
- Direct HTTP to 10.0.4.69:11434 confirmed working
- 19 models available (qwen3-coder-next 51GB, llama3.3:70b, deepseek-coder-v2, etc.)
- Provider `agx_ollama` configured in configs/router/providers.json

## Phase 13 — Security Recovery

Status: COMPLETED

### Completed
- Sandbox mount check: PASS (false positive in `/:/` pattern fixed)
- `.env` confirmed gitignored

## Phase 14 — Final Integration

Status: COMPLETED

### Completed
- All 6 validation tests returncode 0
- All final reports generated
- HANDOFF.md complete

## Key Architecture Decisions
- Docker TCP :2375 for git-bash compatibility instead of named pipes
- Custom bridge network (172.28.0.0/16) for service isolation
- C drive mounted read-only for security
- Deterministic router over ML-based routing for reliability
- Environment variable pattern for credentials with dry-run fallback
- SQLite over JSON for memory (searchability, compaction)
