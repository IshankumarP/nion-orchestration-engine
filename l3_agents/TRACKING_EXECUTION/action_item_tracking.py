
import random

def run(dep_outputs):
    """
    Tracks action items to completion; returns status snapshots (mocked).
    """
    statuses = ["Not started", "In progress", "Blocked", "Completed"]
    outputs = []
    items = [line for line in dep_outputs if line.startswith("• Action")]
    if not items:
        # if only raw text present, create some placeholders
        items = dep_outputs[:3] or ["Integrate API", "Prepare UI", "Run tests"]
    for i, item in enumerate(items[:5], 1):
        status = random.choices(statuses, weights=[20,50,15,15])[0]
        progress = {
            "Not started": "0%",
            "In progress": f"{random.randint(10,75)}%",
            "Blocked": f"{random.randint(0,40)}%",
            "Completed": "100%"
        }[status]
        outputs.append(f"• Tracking: Item {i} — {status} — Progress: {progress} — Source: {item[:80]}")
    return outputs
