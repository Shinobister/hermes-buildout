import hashlib, json
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parents[2]
CACHE = ROOT / "04_cache_system" / "response_cache"
CACHE.mkdir(parents=True, exist_ok=True)

def key(prompt: str) -> str:
    return hashlib.sha256(prompt.encode("utf-8")).hexdigest()

def put(prompt: str, response: str):
    k = key(prompt)
    path = CACHE / f"{k}.json"
    path.write_text(json.dumps({"prompt": prompt, "response": response, "ts": datetime.now().isoformat()}, indent=2), encoding="utf-8")
    return path

def get(prompt: str):
    path = CACHE / f"{key(prompt)}.json"
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))

if __name__ == "__main__":
    import sys
    if len(sys.argv) >= 3 and sys.argv[1] == "put":
        print(put(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else ""))
    elif len(sys.argv) >= 3 and sys.argv[1] == "get":
        print(get(sys.argv[2]))
    else:
        print("usage: cache.py put <prompt> <response> | get <prompt>")
