# MASTER_MICROTASKS.md

## Phase 0 — Execution Skeleton

- [ ] 0.01 Validate root folder structure
- [ ] 0.02 Validate required prompt files
- [ ] 0.03 Validate required contract files
- [ ] 0.04 Run `validation/scripts/validate_structure.py`
- [ ] 0.05 Update `PROJECT_STATUS.md`
- [ ] 0.06 Write Telegram dry-run start message
- [ ] 0.07 Initialize Git safely if not already initialized

## Phase 1 — Docker Foundation

- [ ] 1.01 Validate Docker Compose syntax
- [ ] 1.02 Add validation-runner service
- [ ] 1.03 Add sandbox-shell service
- [ ] 1.04 Add Redis cache service
- [ ] 1.05 Add Postgres/pgvector service
- [ ] 1.06 Confirm no unsafe host mounts
- [ ] 1.07 Run Docker health check
- [ ] 1.08 Save Docker validation report

## Phase 2 — Runtime CLI

- [ ] 2.01 Run CLI help
- [ ] 2.02 Run status command
- [ ] 2.03 Run health command
- [ ] 2.04 Run memory-write command
- [ ] 2.05 Run memory-read command
- [ ] 2.06 Run route-dry-run command
- [ ] 2.07 Run telegram-dry-run command
- [ ] 2.08 Run cache-stats command

## Phase 3 — Memory System

- [ ] 3.01 Create/validate SQLite schema
- [ ] 3.02 Insert memory fact
- [ ] 3.03 Read memory fact
- [ ] 3.04 Search memory
- [ ] 3.05 Write session summary
- [ ] 3.06 Validate persistence

## Phase 4 — Cache System

- [ ] 4.01 Store cache entry
- [ ] 4.02 Retrieve cache entry
- [ ] 4.03 Confirm cache miss behavior
- [ ] 4.04 Report cache stats

## Phase 5 — Model Router

- [ ] 5.01 Run deterministic route dry-run
- [ ] 5.02 Validate local/simple routing
- [ ] 5.03 Validate coding/DeepSeek routing
- [ ] 5.04 Validate architecture/Claude routing
- [ ] 5.05 Validate fallback routing
- [ ] 5.06 Save routing decision logs

## Phase 6 — Telegram Control Plane

- [ ] 6.01 Validate Telegram environment loader
- [ ] 6.02 Write dry-run message
- [ ] 6.03 Attempt live send only if credentials exist
- [ ] 6.04 Record blocked status if credentials missing

## Phase 7 — GitHub Backup

- [ ] 7.01 Run secret scan
- [ ] 7.02 Initialize git if needed
- [ ] 7.03 Create local checkpoint commit
- [ ] 7.04 Create rollback tag when safe
- [ ] 7.05 Document remote GitHub setup

## Phase 8 — Hermes Runtime Integration

- [ ] 8.01 Detect Hermes availability
- [ ] 8.02 Mark blocked if missing
- [ ] 8.03 If present, run sandbox file operation test
- [ ] 8.04 Save Hermes integration report

## Phase 9 — Playwright MCP

- [ ] 9.01 Detect Playwright availability
- [ ] 9.02 If available, run screenshot test
- [ ] 9.03 If available, run DOM extraction test
- [ ] 9.04 If unavailable, write install/blocker report

## Phase 10 — Gmail MCP

- [ ] 10.01 Validate draft-only policy
- [ ] 10.02 Validate credential check
- [ ] 10.03 Generate mock draft
- [ ] 10.04 Record live integration blocked unless explicitly configured

## Phase 11 — Benchmarks

- [ ] 11.01 Run memory benchmark
- [ ] 11.02 Run cache benchmark
- [ ] 11.03 Run routing benchmark
- [ ] 11.04 Run Docker benchmark
- [ ] 11.05 Generate benchmark report

## Phase 12 — AGX-HUB Bridge

- [ ] 12.01 Read Ollama endpoint config
- [ ] 12.02 Probe `/api/tags`
- [ ] 12.03 Mark offline safely if unreachable
- [ ] 12.04 Save AGX bridge report

## Phase 13 — Security and Recovery

- [ ] 13.01 Scan Compose mounts
- [ ] 13.02 Confirm `.env` ignored
- [ ] 13.03 Create emergency shutdown report
- [ ] 13.04 Validate rollback notes

## Phase 14 — Final Integration and Handoff

- [ ] 14.01 Run all validations
- [ ] 14.02 Repair failures
- [ ] 14.03 Generate final reports
- [ ] 14.04 Generate `HANDOFF.md`
- [ ] 14.05 Final Git checkpoint if safe
