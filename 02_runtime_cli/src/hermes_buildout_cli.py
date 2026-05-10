#!/usr/bin/env python3
import argparse
import os
import sqlite3
import hashlib
import json
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parents[2]
MEMORY_DB = ROOT / "03_memory_system" / "sqlite" / "memory.sqlite"
CACHE_DIR = ROOT / "04_cache_system" / "response_cache"
LOG_DIR = ROOT / "logs" / "commands"

def log(name, data):
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    p = LOG_DIR / f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{name}.log"
    p.write_text(str(data) + "\n", encoding="utf-8")
    return p

def status(args):
    p = ROOT / "PROJECT_STATUS.md"
    print(p.read_text(encoding="utf-8") if p.exists() else "PROJECT_STATUS.md missing")

def health(args):
    checks = {
        "root_exists": ROOT.exists(),
        "memory_db_parent_exists": MEMORY_DB.parent.exists(),
        "cache_dir_parent_exists": CACHE_DIR.parent.exists(),
        "logs_exists": (ROOT / "logs").exists(),
    }
    log("health", json.dumps(checks, indent=2))
    print(json.dumps(checks, indent=2))

def ensure_memory():
    MEMORY_DB.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(MEMORY_DB)
    con.execute("CREATE TABLE IF NOT EXISTS facts (id INTEGER PRIMARY KEY, ts TEXT, category TEXT, content TEXT)")
    con.commit()
    return con

def memory_write(args):
    con = ensure_memory()
    con.execute("INSERT INTO facts (ts, category, content) VALUES (?, ?, ?)", (datetime.now().isoformat(), args.category, args.content))
    con.commit()
    con.close()
    print("MEMORY_WRITE_OK")

def memory_read(args):
    con = ensure_memory()
    rows = con.execute("SELECT id, ts, category, content FROM facts ORDER BY id DESC LIMIT ?", (args.limit,)).fetchall()
    con.close()
    for r in rows:
        print(f"{r[0]} | {r[1]} | {r[2]} | {r[3]}")

def route_dry_run(args):
    text = args.text.lower()
    if any(x in text for x in ["simple", "summarize", "status", "small"]):
        model = "local_ollama_small"
    elif any(x in text for x in ["code", "debug", "script", "docker"]):
        model = "deepseek_coder_or_api"
    elif any(x in text for x in ["architecture", "complex", "strategy", "multi-agent"]):
        model = "claude_reasoning"
    else:
        model = "fallback_default"
    decision = {"input": args.text, "route": model, "ts": datetime.now().isoformat()}
    (ROOT / "memory" / "routing").mkdir(parents=True, exist_ok=True)
    with open(ROOT / "memory" / "routing" / "routing_decisions.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(decision) + "\n")
    print(json.dumps(decision, indent=2))

def cache_stats(args):
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    files = list(CACHE_DIR.glob("*.json"))
    print(json.dumps({"cache_entries": len(files), "cache_dir": str(CACHE_DIR)}, indent=2))

def telegram_dry_run(args):
    out = ROOT / "06_telegram_control" / "dry_run" / "telegram_outbox.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    msg = f"- {datetime.now().isoformat()} DRY_RUN: {args.message}\n"
    with open(out, "a", encoding="utf-8") as f:
        f.write(msg)
    print(f"TELEGRAM_DRY_RUN_WRITTEN {out}")

def main():
    parser = argparse.ArgumentParser("hermes-buildout")
    sub = parser.add_subparsers(required=True)

    sub.add_parser("status").set_defaults(func=status)
    sub.add_parser("health").set_defaults(func=health)

    mw = sub.add_parser("memory-write")
    mw.add_argument("--category", default="general")
    mw.add_argument("content")
    mw.set_defaults(func=memory_write)

    mr = sub.add_parser("memory-read")
    mr.add_argument("--limit", type=int, default=10)
    mr.set_defaults(func=memory_read)

    rd = sub.add_parser("route-dry-run")
    rd.add_argument("text")
    rd.set_defaults(func=route_dry_run)

    cs = sub.add_parser("cache-stats")
    cs.set_defaults(func=cache_stats)

    td = sub.add_parser("telegram-dry-run")
    td.add_argument("message")
    td.set_defaults(func=telegram_dry_run)

    args = parser.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()
