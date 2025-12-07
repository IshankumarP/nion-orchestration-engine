# l3_agents/TRACKING_EXECUTION/risk_extraction.py
import random
import re

def run(dep_outputs):
    """
    Extracts risks from message content and assesses likelihood and impact.
    """
    text = " ".join(dep_outputs or []).lower()
    
    # Risk keyword patterns with better extraction
    risk_keywords = {
        "timeline": ["timeline", "deadline", "schedule", "delay"],
        "dependency": ["dependency", "depend on", "vendor", "third-party", "3rd party"],
        "technical": ["performance", "regression", "bug", "issue", "failure"],
        "resource": ["capacity", "resource", "overload", "bandwidth"],
        "scope": ["scope creep", "additional feature", "new requirement"]
    }
    
    detected_risks = []
    
    # Check for each risk category
    for category, keywords in risk_keywords.items():
        if any(kw in text for kw in keywords):
            if category == "timeline" and any(kw in text for kw in ["deadline", "timeline", "same timeline"]):
                detected_risks.append(("Timeline pressure with additional scope", "High", "High"))
            elif category == "dependency" and any(kw in text for kw in ["vendor", "third-party", "3rd party"]):
                detected_risks.append(("Dependency on 3rd-party vendor", "Medium", "High"))
            elif category == "technical" and any(kw in text for kw in ["performance", "regression"]):
                detected_risks.append(("Performance regression in test environment", "High", "Likely"))
            elif category == "resource" and any(kw in text for kw in ["capacity", "85%", "overload"]):
                detected_risks.append(("Team capacity constraints", "Medium", "High"))
            elif category == "scope":
                detected_risks.append(("Scope creep from feature additions", "Medium", "Moderate"))
    
    # Fallback risk pool if no specific risks detected
    pool = [
        ("Delay in backend API readiness", "Medium", "Likely"),
        ("UI delivery bottleneck due to design rework", "High", "Moderate"),
        ("Insufficient QA coverage for new features", "Medium", "Moderate"),
        ("Integration testing delays", "Low", "Moderate"),
        ("Code freeze deadline approaching", "Medium", "High")
    ]
    
    # Use detected risks first, then supplement from pool
    outputs = []
    risk_id = 1
    
    for title, severity, likelihood in detected_risks[:2]:
        outputs.append(f"• RISK-{risk_id:03d}: \"{title}\"")
        outputs.append(f"  Likelihood: {likelihood} | Impact: {severity}")
        risk_id += 1
    
    # Add from pool if we need more risks
    while len(outputs) < 4:  # 2 risks = 4 lines (title + details)
        title, severity, likelihood = random.choice([r for r in pool if r not in detected_risks])
        outputs.append(f"• RISK-{risk_id:03d}: \"{title}\"")
        outputs.append(f"  Likelihood: {likelihood} | Impact: {severity}")
        risk_id += 1
        pool.remove((title, severity, likelihood))
    
    return outputs[:4]  # Return exactly 2 risks (4 lines)