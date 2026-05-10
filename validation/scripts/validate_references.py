from pathlib import Path
import re, sys, datetime

ROOT = Path(__file__).resolve().parents[2]
report = ROOT / "validation" / "reports" / "reference_validation.md"
report.parent.mkdir(parents=True, exist_ok=True)

# Files that are referenced as operational artifacts and must exist.
must_exist = [
    "CLAUDE.md",
    "BUILDOUT_CONTRACT.md",
    "MICROTASK_RULES.md",
    "VALIDATION_LOOP.md",
    "MASTER_MICROTASKS.md",
    "PROJECT_STATUS.md",
    "PROMPT_START_BUILDOUT.md",
    "PROMPT_CONTINUE_NEXT_MICROTASK.md",
    "PROMPT_VALIDATE_AND_REPAIR.md",
    "PROMPT_GENERATE_HANDOFF.md",
    "HANDOFF.md",
    "validation/reports/REPAIR_REPORT.md",
    "reports/final/FINAL_BUILDOUT_REPORT.md",
    "reports/final/WHAT_WORKS.md",
    "reports/final/WHAT_IS_BLOCKED.md",
    "reports/final/NEXT_STEPS.md",
    "reports/final/OPERATOR_COMMANDS.md",
    "reports/final/VALIDATION_SUMMARY.md",
]

missing = [x for x in must_exist if not (ROOT / x).exists()]

# Scan markdown files for backticked .md references and verify project-local references exist
broken_refs = []
for md in ROOT.rglob("*.md"):
    if ".git" in md.parts:
        continue
    text = md.read_text(encoding="utf-8", errors="ignore")
    refs = re.findall(r"`([^`]+?\.md)`", text)
    for ref in refs:
        if ref.startswith("http") or ref.startswith("/"):
            continue
        # skip glob-ish or explanatory names with spaces that are not paths
        if "\n" in ref or len(ref) > 160:
            continue
        candidate = (md.parent / ref).resolve() if "/" not in ref else (ROOT / ref).resolve()
        root_resolved = ROOT.resolve()
        try:
            candidate.relative_to(root_resolved)
        except ValueError:
            continue
        if ref == "STATUS.md" and (ROOT / "STATUS.md").exists():
            continue
        if not candidate.exists():
            broken_refs.append(f"{md.relative_to(ROOT)} -> {ref}")

status = "PASS" if not missing and not broken_refs else "FAIL"
lines = [
    "# Reference Validation",
    "",
    f"Date: {datetime.datetime.now().isoformat()}",
    f"Status: {status}",
    "",
    "## Missing required files",
]
lines += [f"- {x}" for x in missing] if missing else ["None"]
lines += ["", "## Broken markdown references"]
lines += [f"- {x}" for x in broken_refs] if broken_refs else ["None"]
report.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(status)
sys.exit(0 if status == "PASS" else 1)
