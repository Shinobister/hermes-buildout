# STATUS — 08_hermes_integration

Status: PARTIALLY_COMPLETED

Current microtask: 8.04 — Hermes integration documented

Last validation: 2026-05-11 — detect_hermes.py returns PARTIALLY_BLOCKED_ON_AGX_ONLY

Blockers: Hermes agent not installed on local Windows PATH — available on AGX (10.0.4.69) via SSH at ~/.local/bin/hermes

## Summary

- Local detection: BLOCKED — no Hermes on Windows PATH
- AGX detection: PASS — hermes found at /home/shino/.local/bin/hermes (installed via NousResearch official install script)
- Router provider `agx_ollama` can delegate to AGX where Hermes is available
- To unblock fully: install Hermes on Windows PATH or configure SSH tunneling to AGX Hermes endpoint
