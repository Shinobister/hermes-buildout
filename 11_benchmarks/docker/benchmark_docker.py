"""Docker infrastructure benchmarks: container health, cross-container latency, service responsiveness."""
import subprocess, json, time, sys, socket
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "11_benchmarks" / "runner"))

results = []

def bench(name, fn):
    t0 = time.time()
    try:
        ok, detail = fn()
        elapsed = round(time.time() - t0, 3)
        results.append({"name": name, "returncode": 0 if ok else 1, "elapsed": elapsed, "detail": detail})
    except Exception as e:
        elapsed = round(time.time() - t0, 3)
        results.append({"name": name, "returncode": 1, "elapsed": elapsed, "detail": str(e)})

def docker_ps():
    """Verify Docker daemon responds."""
    r = subprocess.run(["docker", "ps", "--format", "{{.Names}}"], capture_output=True, text=True, timeout=15)
    if r.returncode != 0:
        return False, r.stderr.strip()
    containers = [n for n in r.stdout.strip().split("\n") if n]
    expected = {"compose-sandbox-shell-1", "compose-validation-runner-1", "compose-redis-cache-1", "compose-postgres-pgvector-1"}
    found = set(containers)
    missing = expected - found
    if missing:
        return False, f"Missing containers: {missing}"
    return True, f"All 4 containers running: {', '.join(sorted(containers))}"

def redis_ping():
    """Ping Redis via docker exec."""
    r = subprocess.run(
        ["docker", "exec", "compose-redis-cache-1", "redis-cli", "ping"],
        capture_output=True, text=True, timeout=15
    )
    if r.returncode != 0:
        return False, r.stderr.strip() or r.stdout.strip()
    return r.stdout.strip() == "PONG", r.stdout.strip()

def postgres_query():
    """Run a simple Postgres query to verify responsiveness."""
    r = subprocess.run(
        ["docker", "exec", "compose-postgres-pgvector-1",
         "psql", "-U", "hermes", "-d", "hermes_memory", "-c", "SELECT 1 AS ok;"],
        capture_output=True, text=True, timeout=15
    )
    if r.returncode != 0:
        return False, r.stderr.strip() or r.stdout.strip()
    return "1 row" in r.stdout, r.stdout.strip()[-200:]

def sandbox_uptime():
    """Check sandbox-shell is responsive."""
    r = subprocess.run(
        ["docker", "exec", "compose-sandbox-shell-1", "uptime"],
        capture_output=True, text=True, timeout=15
    )
    if r.returncode != 0:
        return False, r.stderr.strip()
    return True, r.stdout.strip()

def cross_container_dns():
    """Verify container-to-container DNS resolution on the custom network."""
    r = subprocess.run(
        ["docker", "exec", "compose-sandbox-shell-1",
         "getent", "hosts", "redis-cache"],
        capture_output=True, text=True, timeout=15
    )
    if r.returncode != 0:
        return False, r.stderr.strip() or "DNS resolution failed"
    ip = r.stdout.strip().split()[0] if r.stdout.strip() else "unknown"
    return ip.startswith("172.28."), f"redis-cache resolves to {ip}"

def compose_config():
    """Validate docker-compose config parses correctly."""
    compose_file = ROOT / "01_docker_foundation" / "compose" / "docker-compose.yml"
    r = subprocess.run(
        ["docker", "compose", "-f", str(compose_file), "config"],
        capture_output=True, text=True, timeout=30
    )
    if r.returncode != 0:
        return False, r.stderr.strip()
    return True, "Compose config valid"

# Run all benchmarks
bench("docker_ps", docker_ps)
bench("redis_ping", redis_ping)
bench("postgres_query", postgres_query)
bench("sandbox_uptime", sandbox_uptime)
bench("cross_container_dns", cross_container_dns)
bench("compose_config", compose_config)

# Report
report_path = ROOT / "11_benchmarks" / "reports" / "DOCKER_BENCHMARK_REPORT.md"
lines = ["# Docker Benchmark Report", "", f"Date: {time.strftime('%Y-%m-%dT%H:%M:%S')}", ""]
all_pass = True
for r in results:
    status = "PASS" if r["returncode"] == 0 else "FAIL"
    if r["returncode"] != 0:
        all_pass = False
    lines.append(f"## {r['name']}")
    lines.append(f"- status: {status}")
    lines.append(f"- elapsed: {r['elapsed']}s")
    lines.append(f"- detail: {r['detail']}")
    lines.append("")
lines.append(f"## Summary")
lines.append(f"- Total benchmarks: {len(results)}")
lines.append(f"- Passed: {sum(1 for r in results if r['returncode'] == 0)}")
lines.append(f"- Failed: {sum(1 for r in results if r['returncode'] != 0)}")
lines.append(f"- Overall: {'✅ ALL PASS' if all_pass else '❌ SOME FAILED'}")

report_path.write_text("\n".join(lines), encoding="utf-8")
print(json.dumps(results, indent=2))
