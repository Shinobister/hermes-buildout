# What Works

## Core Infrastructure

### Phase 0 — Execution Skeleton
- Structure validation: all required root files and folders exist
- Reference validation: no broken markdown file references

### Phase 2 — Runtime CLI
- `python hermes_buildout_cli.py status` — reads PROJECT_STATUS.md
- `python hermes_buildout_cli.py health` — checks root_exists, memory_db_parent_exists, cache_dir_parent_exists, logs_exists (all true)
- `python hermes_buildout_cli.py memory-write` — inserts facts into SQLite
- `python hermes_buildout_cli.py memory-read` — lists all facts
- `python hermes_buildout_cli.py route-dry-run` — classifies tasks into 4 model tiers
- `python hermes_buildout_cli.py cache-stats` — counts cached entries
- `python hermes_buildout_cli.py telegram-dry-run` — writes to dry-run outbox

### Phase 3 — Memory System (SQLite)
- Schema auto-creates `facts` table with ts/category/content columns
- `add_fact()` — inserts timestamped categorical facts
- `list_facts()` — returns all rows in descending order
- `search_memory.py` — substring search across category and content
- `compact_memory.py` — deduplicates top 50 facts into markdown summary
- Database file: `03_memory_system/sqlite/memory.db`

### Phase 4 — Cache System
- SHA256 key generation from prompt text
- JSON file storage in `04_cache_system/response_cache/`
- `put()` — stores prompt + response with timestamp
- `get()` — retrieves by prompt, returns None on miss
- `stats()` — returns total entry count

### Phase 5 — Model Router
- Deterministic routing by keyword matching:
  - `simple/small/summarize/extract` → `ollama_local_small`
  - `code/debug/docker/script/function/error` → `deepseek_coder`
  - `architecture/strategy/complex/design` → `claude_reasoning`
  - No match → `fallback_default`
- Returns `RouteDecision` dataclass with task, model, reason, timestamp

### Phase 6 — Telegram Control
- Live sends working via `tg_notify.py` (message_ids: 101, 103, 109)
- Bot: @BishClaudeBot (chat_id: 5700877506)
- Dry-run fallback working when env vars not set
- Outbox documented in `06_telegram_control/dry_run/telegram_outbox.md`

### Phase 7 — GitHub Backup
- Secret scan PASS (no API keys or tokens detected)
- Git initialized with remote at Shinobister/hermes-buildout
- Initial commit (8d2f9d4) pushed

### Phase 9 — Playwright MCP
- Playwright package detected (PLAYWRIGHT_PACKAGE_PRESENT)
- Smoke test PASS

### Phase 10 — Gmail MCP
- Mock draft generated at `10_mcp_gmail/mock_tests/mock_draft_output.json`
- Draft-only policy documented

### Phase 11 — Benchmarks
- Structure benchmark: PASS
- References benchmark: PASS
- CLI health benchmark: PASS
- Router benchmark: PASS

### Phase 13 — Security Recovery
- Sandbox mount check: PASS (false positive in `/:/` pattern fixed)
- `.env` confirmed gitignored

### Phase 14 — Final Integration
- All 6 validation tests returncode 0
- VALIDATION_SUMMARY.md generated

## Docker Configuration
- Docker Desktop v29.4.2 installed
- Compose with 4 services (sandbox-shell, validation-runner, redis-cache, postgres-pgvector)
- C drive mounted read-only for full repo access
- Redis port 6379 and Postgres port 5432 exposed
- Custom bridge network with internet DNS
- Daemon configured for TCP access (git-bash compatible)
