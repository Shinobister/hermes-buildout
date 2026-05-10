import subprocess, sys, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
report = ROOT / "reports" / "final" / "VALIDATION_SUMMARY.md"
report.parent.mkdir(parents=True, exist_ok=True)

tests = [
    ("structure", [sys.executable, "validation/scripts/validate_structure.py"]),
    ("references", [sys.executable, "validation/scripts/validate_references.py"]),
    ("cli_health", [sys.executable, "02_runtime_cli/src/hermes_buildout_cli.py", "health"]),
    ("router", [sys.executable, "05_model_router/router_src/router.py", "architecture design"]),
    ("secret_scan", [sys.executable, "07_github_backup/scripts/secret_scan.py"]),
    ("sandbox_mounts", [sys.executable, "13_security_recovery/sandbox_checks/check_sandbox_mounts.py"]),
]

lines = ["# Final Validation Summary", "", f"Date: {datetime.datetime.now().isoformat()}", ""]
overall = 0
for name, cmd in tests:
    proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    if proc.returncode != 0:
        overall = 1
    lines.append(f"## {name}")
    lines.append(f"- returncode: {proc.returncode}")
    lines.append("```text")
    lines.append((proc.stdout + proc.stderr)[-1000:])
    lines.append("```")
    lines.append("")

report.write_text("\n".join(lines), encoding="utf-8")
print(report)
raise SystemExit(overall)
