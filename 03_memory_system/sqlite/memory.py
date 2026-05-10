import sqlite3
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parents[2]
DB = ROOT / "03_memory_system" / "sqlite" / "memory.sqlite"
SCHEMA = ROOT / "03_memory_system" / "sqlite" / "schema.sql"

def connect():
    DB.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB)
    con.executescript(SCHEMA.read_text(encoding="utf-8"))
    con.commit()
    return con

def add_fact(category, content):
    con = connect()
    con.execute("INSERT INTO facts (ts, category, content) VALUES (?, ?, ?)", (datetime.now().isoformat(), category, content))
    con.commit()
    con.close()

def list_facts(limit=20):
    con = connect()
    rows = con.execute("SELECT id, ts, category, content FROM facts ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
    con.close()
    return rows

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("action", choices=["add", "list"])
    p.add_argument("--category", default="general")
    p.add_argument("--content", default="")
    p.add_argument("--limit", type=int, default=20)
    a = p.parse_args()
    if a.action == "add":
        add_fact(a.category, a.content)
        print("OK")
    else:
        for row in list_facts(a.limit):
            print(row)
