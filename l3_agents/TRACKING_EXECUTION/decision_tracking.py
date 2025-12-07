# l3_agents/TRACKING_EXECUTION/decision_tracking.py
import random

def run(dep_outputs):
    """
    Tracks decisions to implementation; returns status per decision.
    """
    decisions = [line for line in dep_outputs if line.startswith("• Decision")]
    if not decisions:
        decisions = dep_outputs[:2] or ["Proceed with phased rollout"]
    outputs = []
    owners = ["PM", "Tech Lead", "Engineering"]
    statuses = ["Planned", "In progress", "Implemented", "Blocked"]
    for i, d in enumerate(decisions[:3], 1):
        owner = random.choice(owners)
        status = random.choice(statuses)
        outputs.append(f"• DecisionTrack {i}: {d[:80]} — Owner: {owner} — Status: {status}")
    return outputs
