import os, json, urllib.request, urllib.parse
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parents[2]
OUTBOX = ROOT / "06_telegram_control" / "dry_run" / "telegram_outbox.md"

def notify(message: str, live: bool = False):
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")
    if not live or not token or not chat_id:
        OUTBOX.parent.mkdir(parents=True, exist_ok=True)
        with open(OUTBOX, "a", encoding="utf-8") as f:
            f.write(f"- {datetime.now().isoformat()} DRY_RUN_OR_BLOCKED: {message}\n")
        return {"status": "DRY_RUN_OR_BLOCKED", "outbox": str(OUTBOX)}

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    data = urllib.parse.urlencode({"chat_id": chat_id, "text": message}).encode()
    with urllib.request.urlopen(url, data=data, timeout=15) as resp:
        body = resp.read().decode()
    return {"status": "SENT", "response": body}

if __name__ == "__main__":
    import sys
    live = "--live" in sys.argv
    msg = " ".join([a for a in sys.argv[1:] if a != "--live"]) or "Hermes buildout test"
    print(json.dumps(notify(msg, live=live), indent=2))
