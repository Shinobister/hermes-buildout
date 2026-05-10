from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parents[2]
DB = ROOT / "03_memory_system" / "sqlite" / "memory.sqlite"
OUT = ROOT / "memory" / "session" / "compact_summary.md"

OUT.parent.mkdir(parents=True, exist_ok=True)

if not DB.exists():
    OUT.write_text("# Compact Summary\n\nNo memory database exists yet.\n", encoding="utf-8")
    print("NO_MEMORY_DB")
    raise SystemExit(0)

con = sqlite3.connect(DB)
rows = con.execute("SELECT category, content FROM facts ORDER BY id DESC LIMIT 50").fetchall()
con.close()

seen = set()
lines = ["# Compact Summary", ""]
for cat, content in rows:
    key = (cat, content)
    if key in seen:
        continue
    seen.add(key)
    lines.append(f"- **{cat}**: {content}")

OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"WROTE {OUT}")
