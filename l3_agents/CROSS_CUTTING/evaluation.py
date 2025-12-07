# l3_agents/CROSS_CUTTING/evaluation.py
import random

def run(dep_outputs):
    """
    Evaluates outputs for clarity, completeness and tone (mocked).
    """
    checks = {
        "Clarity": random.choice(["PASS","PASS","WARN"]),
        "Completeness": random.choice(["PASS","WARN","PASS"]),
        "Tone": random.choice(["PASS","PASS","WARN"])
    }
    return [f"• {k}: {v}" for k, v in checks.items()]
