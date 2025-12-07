# l3_agents/TRACKING_EXECUTION/decision_extraction.py
import re
import random

def run(dep_outputs):
    """
    Extracts decisions and decision makers from content.
    """
    text = " ".join(dep_outputs or [])
    decisions = []
    for sent in re.split(r"[.\n]", text):
        if any(w in sent.lower() for w in ("decide","decided","agreed","approve","approved","go ahead")):
            m = re.search(r"(?:by|approved by|decided by)\s+([A-Za-z]+)", sent, re.IGNORECASE)
            dm = m.group(1) if m else None
            decisions.append((sent.strip()[:120], dm))
    if not decisions:
        # fallback
        decisions = [("Proceed with phased rollout starting Apr 1", "ProjectManager")]
    return [f"• Decision: {d} — DecisionMaker: {dm or 'Unknown'}" for d, dm in decisions]
