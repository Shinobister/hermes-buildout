import subprocess, sys, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
compose = ROOT / "01_docker_foundation" / "compose" / "docker-compose.yml"
report = ROOT / "01_docker_foundation" / "validation" / "DOCKER_HEALTH_REPORT.md"
raw = ROOT / "logs" / "docker" / "docker_compose_config.log"
report.parent.mkdir(parents=True, exist_ok=True)
raw.parent.mkdir(parents=True, exist_ok=True)

cmd = ["docker", "compose", "-f", str(compose), "config"]
try:
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    raw.write_text(proc.stdout + "\nSTDERR:\n" + proc.stderr, encoding="utf-8")
    status = "PASS" if proc.returncode == 0 else "FAIL"
except FileNotFoundError:
    status = "BLOCKED_DOCKER_NOT_INSTALLED"
    raw.write_text("docker command not found", encoding="utf-8")
except Exception as e:
    status = "FAIL"
    raw.write_text(repr(e), encoding="utf-8")

report.write_text(f"""# Docker Health Report

Date: {datetime.datetime.now().isoformat()}
Status: {status}
Command: {' '.join(cmd)}
Raw log: {raw}
""", encoding="utf-8")

print(status)
sys.exit(0 if status == "PASS" else 1)
