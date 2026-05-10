import os, json, urllib.request, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
report = ROOT / "12_agx_bridge" / "validation" / "OLLAMA_PROBE_REPORT.md"
report.parent.mkdir(parents=True, exist_ok=True)
base = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/")
url = base + "/api/tags"

try:
    with urllib.request.urlopen(url, timeout=5) as resp:
        body = resp.read().decode("utf-8")
    status = "PASS"
    detail = body[:1000]
except Exception as e:
    status = "BLOCKED_OR_OFFLINE"
    detail = repr(e)

report.write_text(f"""# Ollama Probe Report

Date: {datetime.datetime.now().isoformat()}
Endpoint: {url}
Status: {status}

Detail:

```text
{detail}
```
""", encoding="utf-8")

print(status)
