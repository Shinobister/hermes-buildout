# CLAUDE.md — Hermes Buildout 01

You are Claude Code. This is the real buildout project.

The educational package may have produced lessons and scaffolding. This package must produce working infrastructure.

## Absolute instruction

Build working functionality at the subfolder level.

Do not generate only lessons.
Do not generate only architecture docs.
Do not generate only README files.
Do not generate fake tests.
Do not print “complete” without validation output.

## Build philosophy

Tiny build loops:

1. Implement.
2. Validate.
3. Log.
4. Repair if needed.
5. Update status.
6. Update memory.
7. Notify Telegram if configured.
8. Commit checkpoint if safe.

## Primary deliverable

A working local lab with:

- Docker Compose foundation
- local CLI
- SQLite memory
- prompt/response cache
- deterministic router
- Telegram notification layer
- GitHub checkpointing
- Hermes detection/integration wrapper
- Playwright MCP test harness
- Gmail MCP draft-only policy
- benchmark runner
- AGX/Ollama endpoint probe
- security/recovery scripts
- final validation report
- `HANDOFF.md`

## Runtime assumptions

Default environment:

- Linux, WSL2, or Ubuntu VM
- Docker available or install instructions produced
- Python 3.10+ preferred
- credentials may be absent

## External-service rule

If a credential is missing:

- do not fake success
- mark as `BLOCKED_EXTERNAL_CREDENTIAL_REQUIRED`
- validate dry-run behavior instead

## Required status updates

After every microtask, update:

- root `PROJECT_STATUS.md`
- relevant module `STATUS.md`
- relevant validation report
- relevant memory file

## Telegram communication requirement

When Telegram is configured:

- send message on phase start
- send message on phase complete
- send message on validation failure
- send message on blocked external credential

If Telegram is not configured:

- write would-have-sent messages to `06_telegram_control/dry_run/telegram_outbox.md`

## Memory requirement

Maintain:

- `memory/project/build_memory.md`
- `memory/session/current_session.md`
- `memory/decisions/architecture_decisions.md`
- `memory/failures/failure_log.md`
- `memory/routing/routing_decisions.md`

## GitHub checkpoint requirement

After any phase passes:

- run secret scan
- commit checkpoint if git is configured
- tag major phase if appropriate

If GitHub remote is not configured:

- create local git checkpoint
- document remote setup

## Validation evidence requirement

Every implemented function must have:

- a test or command
- an output file under `logs/`
- a report under `validation/reports/`

## Phase implementation requirements

### Phase 0 — Execution Skeleton

Use:

- `validation/scripts/validate_structure.py`
- `validation/scripts/validate_references.py`

Output:

- `validation/reports/structure_validation.md`
- `validation/reports/reference_validation.md`

### Phase 1 — Docker Foundation

Use:

- `01_docker_foundation/compose/docker-compose.yml`
- `01_docker_foundation/healthchecks/check_docker.py`

Output:

- `01_docker_foundation/validation/DOCKER_HEALTH_REPORT.md`
- `logs/docker/docker_compose_config.log`

### Phase 2 — Runtime CLI

Use:

- `02_runtime_cli/src/hermes_buildout_cli.py`

Validate commands:

- `status`
- `health`
- `memory-write`
- `memory-read`
- `route-dry-run`
- `telegram-dry-run`
- `cache-stats`

### Phase 3 — Memory System

Use:

- `03_memory_system/sqlite/schema.sql`
- `03_memory_system/sqlite/memory.py`
- `03_memory_system/search/search_memory.py`
- `03_memory_system/compaction/compact_memory.py`

### Phase 4 — Cache System

Use:

- `04_cache_system/prompt_cache/cache.py`

### Phase 5 — Model Router

Use:

- `05_model_router/router_src/router.py`

### Phase 6 — Telegram Control Plane

Use:

- `06_telegram_control/bot_src/telegram_notify.py`

### Phase 7 — GitHub Backup

Use:

- `07_github_backup/scripts/secret_scan.py`
- `07_github_backup/scripts/checkpoint.sh`

### Phase 8 — Hermes Integration

Use:

- `08_hermes_integration/detect/detect_hermes.py`

### Phase 9 — Playwright MCP

Use:

- `09_mcp_playwright/browser_tests/playwright_smoke_test.py`

### Phase 10 — Gmail MCP

Use:

- `10_mcp_gmail/mock_tests/mock_draft.py`

### Phase 11 — Benchmarks

Use:

- `11_benchmarks/runner/run_benchmarks.py`

### Phase 12 — AGX Bridge

Use:

- `12_agx_bridge/ollama_probe/probe_ollama.py`

### Phase 13 — Security Recovery

Use:

- `13_security_recovery/sandbox_checks/check_sandbox_mounts.py`

### Phase 14 — Final Integration

Use:

- `14_final_integration/all_tests/run_all_validations.py`
- `PROMPT_GENERATE_HANDOFF.md`

Required final output:

- `HANDOFF.md`
- `reports/final/FINAL_BUILDOUT_REPORT.md`
- `reports/final/WHAT_WORKS.md`
- `reports/final/WHAT_IS_BLOCKED.md`
- `reports/final/NEXT_STEPS.md`
- `reports/final/OPERATOR_COMMANDS.md`
- `reports/final/VALIDATION_SUMMARY.md`

## Start instruction

Begin with Phase 0. Build, validate, log, update status.
