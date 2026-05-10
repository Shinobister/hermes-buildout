import sys
from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parents[2]
DB = ROOT / "03_memory_system" / "sqlite" / "memory.sqlite"

query = " ".join(sys.argv[1:]).lower()
if not DB.exists():
    print("NO_MEMORY_DB")
    raise SystemExit(0)

con = sqlite3.connect(DB)
rows = con.execute("SELECT id, ts, category, content FROM facts").fetchall()
con.close()
for row in rows:
    if query in row[3].lower() or query in row[2].lower():
        print(row)
