# Next Steps

## Immediate

1. **Git checkpoint + push**
   ```bash
   git add -A && git commit -m "Phase 12+8 completion: AGX bridge, Hermes on AGX, report updates"
   git push
   ```

2. **Run full validation suite** (confirm everything green before push)
   ```bash
   python 14_final_integration/all_tests/run_all_validations.py
   ```

3. **Send final Telegram milestone**
   ```bash
   python ~/Documents/tg_notify.py "Hermes Buildout 01 — all 14 phases implemented and validated."
   ```

## Short Term

4. **Set Telegram env vars** for the project's own notify script:
   ```bash
   export TELEGRAM_BOT_TOKEN="set_me"  # Get from BotFather
   export TELEGRAM_CHAT_ID="5700877506"
   ```
   Add to `~/.bashrc` or `~/.secrets` so `telegram_notify.py` works in env-var mode.

5. **Migrate tg_notify.py** to read from env vars instead of hardcoded tokens.

6. **Install Hermes on Windows PATH** to fully unblock Phase 8 local detection.

7. **Configure DeepSeek API key** for the code/debug router tier:
   ```bash
   export DEEPSEEK_API_KEY="sk-..."
   export DEEPSEEK_BASE_URL="https://api.deepseek.com/v1"
   ```

## Medium Term

8. **Wire up Gmail API** — enable live draft creation (currently mock-only).

9. **Implement cache eviction** — add TTL or LRU policy to prompt cache.

10. **Run memory compaction periodically** — `python 03_memory_system/compaction/compact_memory.py`

11. **Add auth to exposed ports** — Redis :6379 and Postgres :5432 currently open.

## Long Term

12. **Add more Docker services** — vector DB, inference endpoints, monitoring.

13. **Integrate AGX Ollama deeper** — route more model categories to AGX (qwen3-coder-next, llama3.3:70b).

14. **AGX-side automation** — set up scheduled Hermes updates, model pulls, health monitoring.
