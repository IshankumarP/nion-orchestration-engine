# l3_agents/TRACKING_EXECUTION/issue_tracking.py
import random

def run(dep_outputs):
    """
    Tracks issues to resolution and returns snapshots.
    """
    issues = [line for line in dep_outputs if line.startswith("• Issue")]
    if not issues:
        issues = dep_outputs[:3] or ["Test failure in CI", "Data mismatch in stage"]
    outputs = []
    owners = ["QA Team", "DevOps", "Backend Lead", None]
    statuses = ["Open", "Investigating", "Resolved"]
    for i, issue in enumerate(issues[:4], 1):
        owner = random.choice(owners) or "Unassigned"
        status = random.choice(statuses)
        outputs.append(f"• IssueTrack {i}: {issue[:80]} — Owner: {owner} — Status: {status}")
    return outputs
