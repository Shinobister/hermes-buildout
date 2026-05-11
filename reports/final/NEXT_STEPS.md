# Next Steps

## Immediate (After PC Restart)

1. **Verify Docker daemon**
   ```bash
   docker ps
   docker compose -f 01_docker_foundation/compose/docker-compose.yml config
   ```

2. **Run Docker health checks**
   ```bash
   python 01_docker_foundation/healthchecks/check_docker.py
   ```

3. **Run full validation suite**
   ```bash
   python 14_final_integration/all_tests/run_all_validations.py
   ```

4. **Git checkpoint**
   ```bash
   git add -A && git commit -m "Phase 1-14: full buildout implementation"
   git push
   ```

## Short Term

5. **Install Hermes agent** — enables Hermes integration and detection tests
6. **Start Ollama locally** or configure AGX bridge — enables local model routing
7. **Set Telegram env vars** in `~/.bashrc` or `~/.secrets`:
   ```bash
   export TELEGRAM_BOT_TOKEN="8589971073:AAFJWVT0hcNIcLln2hwf0lXVTkJ3DlZQDA4"
   export TELEGRAM_CHAT_ID="5700877506"
   ```

## Medium Term

8. **Wire up Gmail API** — for live draft creation (current: mock-only)
9. **Configure DeepSeek API key** — enhances code/technical routing tier
   ```bash
   export DEEPSEEK_API_KEY="sk-..."
   export DEEPSEEK_BASE_URL="https://api.deepseek.com/v1"
   ```
10. **Run memory compaction periodically** — `python 03_memory_system/compaction/compact_memory.py`

## Long Term

11. **Add more Docker services** — vector DB, inference endpoints, monitoring
12. **Implement cache eviction** — current cache grows unbounded (JSON files)
13. **Add authentication to exposed ports** — Redis :6379 and Postgres :5432 currently open
14. **Integrate AGX Ollama** for local inference (Qwen 3:6b at 10.0.4.69)
