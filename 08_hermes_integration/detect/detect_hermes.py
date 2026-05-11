import shutil, subprocess, datetime, os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
report = ROOT / "08_hermes_integration" / "validation" / "HERMES_DETECTION_REPORT.md"
report.parent.mkdir(parents=True, exist_ok=True)

AGX_HOST = os.getenv("AGX_HOST", "10.0.4.69")
AGX_USER = os.getenv("AGX_USER", "shino")

candidates = ["hermes", "hermes-agent"]
found = []
notes = []

# Check local PATH
for c in candidates:
    path = shutil.which(c)
    if path:
        found.append((c, path, "local"))
        notes.append(f"Local {c}: {path}")

# Check AGX via SSH (hermes is in ~/.local/bin, which may not be in non-interactive PATH)
agx_paths = [
    "~/.local/bin/hermes",
    "~/.local/bin/hermes-agent",
    "/usr/local/bin/hermes",
    "/usr/local/bin/hermes-agent",
]
try:
    cmd = "for f in " + " ".join(agx_paths) + "; do test -x \"$f\" && echo \"$f\"; done"
    result = subprocess.run(
        ["ssh", "-o", "ConnectTimeout=5", "-o", "BatchMode=yes",
         f"{AGX_USER}@{AGX_HOST}", cmd],
        capture_output=True, text=True, timeout=15
    )
    output = result.stdout.strip()
    if output:
        for line in output.splitlines():
            line = line.strip()
            if line:
                found.append((line.split("/")[-1], line, "agx"))
                notes.append(f"AGX {line.split('/')[-1]}: {line}")
    else:
        notes.append("AGX SSH check: Hermes not found via explicit paths")
except Exception as e:
    notes.append(f"AGX SSH check skipped: {e}")

if not found:
    status = "BLOCKED_HERMES_NOT_INSTALLED"
    body = "No Hermes executable found on PATH or AGX."
else:
    locations = set(loc for _, _, loc in found)
    if "local" in locations:
        status = "PASS"
    elif "agx" in locations:
        status = "PARTIALLY_BLOCKED_ON_AGX_ONLY"
    else:
        status = "BLOCKED_HERMES_NOT_INSTALLED"
    body = "\n".join(notes) if notes else "No details."

report.write_text(f"""# Hermes Detection Report

Date: {datetime.datetime.now().isoformat()}
Status: {status}

{body}
""", encoding="utf-8")

print(status)
