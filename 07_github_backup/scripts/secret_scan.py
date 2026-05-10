import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
patterns = [
    r"sk-[A-Za-z0-9]{20,}",
    r"ANTHROPIC_API_KEY\s*=\s*[^\\s]*[A-Za-z0-9_-]{12,}",
    r"DEEPSEEK_API_KEY\s*=\s*[^\\s]*[A-Za-z0-9_-]{12,}",
    r"TELEGRAM_BOT_TOKEN\s*=\s*[^\\s]*[A-Za-z0-9:_-]{12,}",
]
bad = []
for p in ROOT.rglob("*"):
    if p.is_file() and p.suffix in [".md", ".py", ".yml", ".yaml", ".env", ".txt", ".json", ".sh"]:
        if ".git" in p.parts:
            continue
        txt = p.read_text(errors="ignore")
        for pat in patterns:
            if re.search(pat, txt):
                bad.append(str(p.relative_to(ROOT)))
                break

report = ROOT / "07_github_backup" / "validation" / "SECRET_SCAN_REPORT.md"
report.parent.mkdir(parents=True, exist_ok=True)
if bad:
    report.write_text("# Secret Scan\n\nStatus: FAIL\n\n" + "\n".join(f"- {x}" for x in bad), encoding="utf-8")
    print("FAIL")
    sys.exit(1)
report.write_text("# Secret Scan\n\nStatus: PASS\n\nNo obvious secrets detected.\n", encoding="utf-8")
print("PASS")
