import json, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
out = ROOT / "10_mcp_gmail" / "mock_tests" / "mock_draft_output.json"
report = ROOT / "10_mcp_gmail" / "validation" / "GMAIL_MOCK_DRAFT_REPORT.md"
out.parent.mkdir(parents=True, exist_ok=True)
report.parent.mkdir(parents=True, exist_ok=True)

draft = {
    "mode": "mock_draft_only",
    "to": "example@example.com",
    "subject": "Hermes Buildout Test Draft",
    "body": "This is a mock draft. No email was sent.",
    "created_at": datetime.datetime.now().isoformat()
}
out.write_text(json.dumps(draft, indent=2), encoding="utf-8")
report.write_text(f"""# Gmail Mock Draft Report

Date: {datetime.datetime.now().isoformat()}
Status: PASS
Output: {out}
No live email was sent.
""", encoding="utf-8")
print("PASS")
