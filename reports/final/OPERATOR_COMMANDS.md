# Operator Commands

All commands run from the project root (`/c/Users/Don/Documents/Claude/hermes-buildout`).

## Core CLI
```bash
# Status and health
python 02_runtime_cli/src/hermes_buildout_cli.py status
python 02_runtime_cli/src/hermes_buildout_cli.py health

# Memory operations
python 02_runtime_cli/src/hermes_buildout_cli.py memory-write
python 02_runtime_cli/src/hermes_buildout_cli.py memory-read

# Router
python 02_runtime_cli/src/hermes_buildout_cli.py route-dry-run

# Cache
python 02_runtime_cli/src/hermes_buildout_cli.py cache-stats

# Telegram
python 02_runtime_cli/src/hermes_buildout_cli.py telegram-dry-run
```

## Docker
```bash
# Ensure daemon is running first
docker ps

# Validate compose
docker compose -f 01_docker_foundation/compose/docker-compose.yml config

# Start all services
docker compose -f 01_docker_foundation/compose/docker-compose.yml up -d

# Health check
python 01_docker_foundation/healthchecks/check_docker.py

# Enter sandbox shell
docker compose -f 01_docker_foundation/compose/docker-compose.yml exec sandbox-shell bash

# View logs
docker compose -f 01_docker_foundation/compose/docker-compose.yml logs -f
```

## Phase Scripts
```bash
# Structure and references
python validation/scripts/validate_structure.py
python validation/scripts/validate_references.py

# Secret scan
python 07_github_backup/scripts/secret_scan.py

# Hermes detection
python 08_hermes_integration/detect/detect_hermes.py

# Playwright smoke test
python 09_mcp_playwright/browser_tests/playwright_smoke_test.py

# Gmail mock draft
python 10_mcp_gmail/mock_tests/mock_draft.py

# Benchmarks
python 11_benchmarks/runner/run_benchmarks.py

# Ollama probe
python 12_agx_bridge/ollama_probe/probe_ollama.py

# Sandbox mount check
python 13_security_recovery/sandbox_checks/check_sandbox_mounts.py

# Final validation
python 14_final_integration/all_tests/run_all_validations.py
```

## Memory System (Direct)
```bash
# Search memory
python -c "from sqlite.memory import list_facts; print(list_facts())"

# Compact memory
python 03_memory_system/compaction/compact_memory.py

# Search by keyword
python 03_memory_system/search/search_memory.py
```

## Git
```bash
# Checkpoint
git add -A && git commit -m "checkpoint message"

# Push to remote
git push origin main
```

## Telegram
```bash
# Send live notification
python /c/Users/Don/Documents/tg_notify.py "[Hermes] : your message"

# View dry-run outbox
cat 06_telegram_control/dry_run/telegram_outbox.md
```

## Environment Setup (Next Session)
```bash
# Source bashrc for Docker PATH
source ~/.bashrc

# Set API keys
export DEEPSEEK_API_KEY="sk-..."
export TELEGRAM_BOT_TOKEN="8589971073:AAFJWVT0hcNIcLln2hwf0lXVTkJ3DlZQDA4"
export TELEGRAM_CHAT_ID="5700877506"
```
