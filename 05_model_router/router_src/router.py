from dataclasses import dataclass
from datetime import datetime
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOG = ROOT / "05_model_router" / "logs" / "routing_decisions.jsonl"

@dataclass
class RouteDecision:
    task: str
    model: str
    reason: str
    ts: str

def route(task: str) -> RouteDecision:
    t = task.lower()
    if any(w in t for w in ["status", "summarize", "small", "simple", "extract"]):
        return RouteDecision(task, "ollama_local_small", "simple/low-cost task", datetime.now().isoformat())
    if any(w in t for w in ["code", "debug", "docker", "script", "function", "error"]):
        return RouteDecision(task, "deepseek_coder", "coding/debug task", datetime.now().isoformat())
    if any(w in t for w in ["architecture", "strategy", "complex", "multi-agent", "design"]):
        return RouteDecision(task, "claude_reasoning", "complex reasoning/design task", datetime.now().isoformat())
    return RouteDecision(task, "fallback_default", "no rule matched", datetime.now().isoformat())

def log_decision(d: RouteDecision):
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(d.__dict__) + "\n")

if __name__ == "__main__":
    import sys
    d = route(" ".join(sys.argv[1:]) or "simple status")
    log_decision(d)
    print(json.dumps(d.__dict__, indent=2))
