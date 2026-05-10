import re, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
compose = ROOT / "01_docker_foundation" / "compose" / "docker-compose.yml"
report = ROOT / "13_security_recovery" / "validation" / "SANDBOX_MOUNT_REPORT.md"
report.parent.mkdir(parents=True, exist_ok=True)

unsafe = []
text = compose.read_text(encoding="utf-8") if compose.exists() else ""
for bad in [":/host", "/:/", "~:/", "$HOME", "/home:/", "/Users:/", "C:\\\\"]:
    if bad in text:
        unsafe.append(bad)

status = "PASS" if not unsafe else "FAIL"
report.write_text(f"""# Sandbox Mount Report

Date: {datetime.datetime.now().isoformat()}
Status: {status}

Unsafe patterns:
{chr(10).join('- ' + x for x in unsafe) if unsafe else 'None detected'}
""", encoding="utf-8")

print(status)
raise SystemExit(0 if status == "PASS" else 1)
