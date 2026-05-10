import subprocess, sys, time, json, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
report = ROOT / "11_benchmarks" / "reports" / "BENCHMARK_REPORT.md"
report.parent.mkdir(parents=True, exist_ok=True)

results = []
start = time.time()

checks = [
    ("structure", [sys.executable, str(ROOT / "validation" / "scripts" / "validate_structure.py")]),
    ("references", [sys.executable, str(ROOT / "validation" / "scripts" / "validate_references.py")]),
    ("cli_health", [sys.executable, str(ROOT / "02_runtime_cli" / "src" / "hermes_buildout_cli.py"), "health"]),
    ("router", [sys.executable, str(ROOT / "05_model_router" / "router_src" / "router.py"), "debug docker script"]),
]

for name, cmd in checks:
    t0 = time.time()
    proc = subprocess.run(cmd, capture_output=True, text=True)
    results.append({
        "name": name,
        "returncode": proc.returncode,
        "elapsed": round(time.time() - t0, 3),
        "stdout": proc.stdout[-500:],
        "stderr": proc.stderr[-500:]
    })

elapsed = round(time.time() - start, 3)
lines = ["# Benchmark Report", "", f"Date: {datetime.datetime.now().isoformat()}", f"Elapsed: {elapsed}s", ""]
for r in results:
    lines.append(f"## {r['name']}")
    lines.append(f"- returncode: {r['returncode']}")
    lines.append(f"- elapsed: {r['elapsed']}")
    lines.append("")

report.write_text("\n".join(lines), encoding="utf-8")
print(json.dumps(results, indent=2))
