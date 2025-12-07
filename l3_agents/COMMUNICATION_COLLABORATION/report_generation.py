# l3_agents/COMMUNICATION_COLLABORATION/report_generation.py
def run(dep_outputs):
    """
    Creates a compact status report / digest.
    """
    report = []
    report.append("=== STATUS REPORT (Auto-generated) ===")
    context = [x for x in dep_outputs if "Milestone" in x or "Progress" in x]
    if context:
        report.append("\nProject:")
        report.extend(context)
    actions = [x for x in dep_outputs if x.startswith("• Action")]
    if actions:
        report.append("\nAction Items:")
        report.extend(actions)
    issues = [x for x in dep_outputs if x.startswith("• Issue")]
    if issues:
        report.append("\nIssues:")
        report.extend(issues)
    risks = [x for x in dep_outputs if x.startswith("• Risk")]
    if risks:
        report.append("\nRisks:")
        report.extend(risks)
    report.append("\n--- End of Report ---")
    return report
