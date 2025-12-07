# l3_agents/TRACKING_EXECUTION/risk_tracking.py
import random

def run(dep_outputs):
    """
    Tracks risks and produces snapshots (owner, mitigation, status).
    """
    risks = [line for line in dep_outputs if line.startswith("• Risk")]
    if not risks:
        risks = dep_outputs[:2] or ["Delay in API readiness", "Vendor dependency"]

    owners = ["Sanjay", "Priya", "Rahul", "Anita", None]
    mitigations = [
        "Escalate to vendor",
        "Allocate extra QA cycles",
        "Defer feature",
        "Increase monitoring",
        "Add contingency tests"
    ]
    outputs = []
    for i, r in enumerate(risks[:5], 1):
        owner = random.choice(owners)
        mitigation = random.choice(mitigations)
        status = random.choice(["Open", "Mitigating", "Closed"])
        owner_str = f"Owner: {owner}" if owner else "Owner: Unassigned"
        outputs.append(f"• RiskSnapshot {i}: {r[:80]} — {owner_str} — Mitigation: {mitigation} — Status: {status}")
    return outputs
