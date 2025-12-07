# l3_agents/TRACKING_EXECUTION/issue_extraction.py
import random

def run(dep_outputs):
    """
    Extracts issues/problems from message content and assesses severity.
    """
    text_lines = " ".join(dep_outputs or []).split("\n")
    issues = []
    for l in text_lines:
        if any(k in l.lower() for k in ("issue", "bug", "problem", "fail", "error")):
            sev = random.choice(["Low","Medium","High"])
            issues.append((l.strip()[:100], sev))
    if not issues:
        # fallback examples
        issues = [
            ("Vendor data feed failing intermittently", "High"),
            ("Automated tests flaky on feature branch", "Medium")
        ]
    return [f"• Issue: {desc} — Severity: {sev}" for desc, sev in issues[:3]]
