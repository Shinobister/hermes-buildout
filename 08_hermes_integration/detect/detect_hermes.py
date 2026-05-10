import shutil, subprocess, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
report = ROOT / "08_hermes_integration" / "validation" / "HERMES_DETECTION_REPORT.md"
report.parent.mkdir(parents=True, exist_ok=True)

candidates = ["hermes", "hermes-agent"]
found = []
for c in candidates:
    path = shutil.which(c)
    if path:
        found.append((c, path))

if not found:
    status = "BLOCKED_HERMES_NOT_INSTALLED"
    body = "No Hermes executable found on PATH."
else:
    status = "PASS"
    body = "\n".join([f"- {c}: {p}" for c, p in found])

report.write_text(f"""# Hermes Detection Report

Date: {datetime.datetime.now().isoformat()}
Status: {status}

{body}
""", encoding="utf-8")

print(status)
