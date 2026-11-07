"""Local pause switch for the retained simulation entrypoints."""
from pathlib import Path
import json


def require_simulation_enabled():
    policy_path = Path(__file__).resolve().parent.parent / "simulation-policy.json"
    try:
        policy = json.loads(policy_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        raise SystemExit("Simulation is paused: missing or invalid simulation-policy.json. Use ST static review.")
    if policy.get("enabled") is not True:
        raise SystemExit("Simulation is paused by user request. Implementation retained; use ST static review.")
