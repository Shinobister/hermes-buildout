from pathlib import Path
import sys, datetime

ROOT = Path(__file__).resolve().parents[2]
required = [
    "START_HERE_README.md",
    "README.md",
    "CLAUDE.md",
    "BUILDOUT_CONTRACT.md",
    "MICROTASK_RULES.md",
    "VALIDATION_LOOP.md",
    "PROJECT_STATUS.md",
    "MASTER_MICROTASKS.md",
    "PROMPT_START_BUILDOUT.md",
    "PROMPT_CONTINUE_NEXT_MICROTASK.md",
    "PROMPT_VALIDATE_AND_REPAIR.md",
    "PROMPT_GENERATE_HANDOFF.md",
    "HANDOFF.md",
    "00_orchestrator",
    "01_docker_foundation",
    "02_runtime_cli",
    "03_memory_system",
    "04_cache_system",
    "05_model_router",
    "06_telegram_control",
    "07_github_backup",
    "08_hermes_integration",
    "09_mcp_playwright",
    "10_mcp_gmail",
    "11_benchmarks",
    "12_agx_bridge",
    "13_security_recovery",
    "14_final_integration",
    "validation/scripts/validate_references.py",
    "02_runtime_cli/src/hermes_buildout_cli.py",
    "01_docker_foundation/compose/docker-compose.yml",
]
missing = [x for x in required if not (ROOT / x).exists()]
out = ROOT / "validation" / "reports" / "structure_validation.md"
out.parent.mkdir(parents=True, exist_ok=True)
stamp = datetime.datetime.now().isoformat()

if missing:
    out.write_text("# Structure Validation\n\nDate: " + stamp + "\nStatus: FAIL\n\nMissing:\n" + "\n".join(f"- {m}" for m in missing) + "\n", encoding="utf-8")
    print("FAIL")
    sys.exit(1)

out.write_text("# Structure Validation\n\nDate: " + stamp + "\nStatus: PASS\n\nAll required root files/folders exist.\n", encoding="utf-8")
print("PASS")
