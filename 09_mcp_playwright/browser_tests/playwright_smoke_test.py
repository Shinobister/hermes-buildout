import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
report = ROOT / "09_mcp_playwright" / "validation" / "PLAYWRIGHT_SMOKE_REPORT.md"
report.parent.mkdir(parents=True, exist_ok=True)

try:
    import playwright  # noqa
    status = "PLAYWRIGHT_PACKAGE_PRESENT"
    detail = "Python playwright package import succeeded. Claude Code should extend this into a browser launch test if browsers are installed."
except Exception as e:
    status = "BLOCKED_PLAYWRIGHT_NOT_INSTALLED"
    detail = repr(e)

report.write_text(f"""# Playwright Smoke Report

Date: {datetime.datetime.now().isoformat()}
Status: {status}
Detail: {detail}
""", encoding="utf-8")

print(status)
