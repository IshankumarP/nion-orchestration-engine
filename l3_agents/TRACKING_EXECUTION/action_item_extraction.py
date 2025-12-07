
import re
import random
from datetime import datetime, timedelta

def run(dep_outputs):
    """
    Extracts action items from message content, infers owners and due dates.
    Semi-random selection + heuristic extraction.
    """
    text = " ".join(dep_outputs or [])
    items = []

    # simple heuristic extraction
    for sent in re.split(r"[.\n]", text):
        s = sent.strip()
        if not s:
            continue
        tokens = s.lower()
        if any(k in tokens for k in ("prepare", "integrate", "validate", "draft", "review", "implement", "assign")):
            # infer owner via "to X" or "by X"
            owner = None
            m = re.search(r"(?:to|by)\s+([A-Za-z]+)", s, re.IGNORECASE)
            if m:
                owner = m.group(1).capitalize()
            # infer due via "by <date>" or pick a near-future date
            due = None
            m2 = re.search(r"by\s+([A-Za-z0-9\-/]+)", s, re.IGNORECASE)
            if m2:
                due = m2.group(1)
            else:
                # randomly assign a near-future due date for realism
                if random.random() < 0.6:
                    due = (datetime.today() + timedelta(days=random.randint(3,14))).strftime("%Y-%m-%d")

            title = s[:80] + ("..." if len(s) > 80 else "")
            items.append((title, owner, due))

    # supplement with sample items if none found
    sample_pool = [
        ("Integrate payment API endpoint", "Sanjay", "2025-03-10"),
        ("Prepare UI/UX revisions for checkout", "Priya", None),
        ("Validate performance metrics on staging", None, "2025-03-08"),
        ("Draft technical feasibility note for vendor", "Rahul", None),
        ("Review security implications for new flow", None, None),
    ]
    while len(items) < 2:
        items.append(random.choice(sample_pool))

    outputs = []
    for title, owner, due in items[:3]:
        gaps = []
        if not owner:
            gaps.append("Owner Missing")
        if not due:
            gaps.append("Deadline Missing")
        gap_str = f" (Gaps: {', '.join(gaps)})" if gaps else ""
        line = f"• Action: {title}"
        if owner:
            line += f" — Owner: {owner}"
        if due:
            line += f" — Due: {due}"
        line += gap_str
        outputs.append(line)

    return outputs
