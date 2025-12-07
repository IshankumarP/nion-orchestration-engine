# l3_agents/COMMUNICATION_COLLABORATION/qna.py

def run(dep_outputs):
    """
    Formulates gap-aware responses to questions by synthesizing information
    from previous L3 agent outputs (knowledge retrieval, extractions, etc.)
    """
    # Parse different types of information from dependencies
    all_text = "\n".join(dep_outputs) if dep_outputs else ""
    
    context_info = []
    action_items = []
    risks = []
    decisions = []
    issues = []
    gaps = []
    
    for line in dep_outputs:
        line_lower = line.lower()
        
        # Extract context/knowledge
        if any(kw in line for kw in ["Milestone", "Progress", "Deliverable", "Release", "Sprint", "Capacity"]):
            context_info.append(line.strip())
        
        # Extract action items
        elif line.strip().startswith("• Action") or "AI-" in line:
            action_items.append(line.strip())
            if "Gaps:" in line or "Missing" in line:
                gaps.append(line.strip())
        
        # Extract risks
        elif line.strip().startswith("• RISK-") or (line.strip().startswith("•") and "Risk:" in line):
            risks.append(line.strip())
        
        # Extract decisions
        elif "DEC-" in line or "Decision" in line:
            decisions.append(line.strip())
        
        # Extract issues
        elif "ISSUE-" in line or (line.strip().startswith("•") and "Issue:" in line):
            issues.append(line.strip())
    
    # Build response
    response = []
    
    # === WHAT I KNOW ===
    if context_info:
        response.append("• WHAT I KNOW:")
        for item in context_info[:5]:
            # Clean up bullet formatting
            clean_item = item.replace("• ", "").strip()
            response.append(f"  - {clean_item}")
        response.append("")
    
    # === WHAT I'VE LOGGED ===
    logged_items = []
    if action_items:
        logged_items.append(f"{len(action_items)} action item(s) extracted")
    if risks:
        logged_items.append(f"{len(risks)//2} risk(s) identified")  # risks are 2 lines each
    if decisions:
        logged_items.append(f"{len(decisions)} decision(s) pending")
    if issues:
        logged_items.append(f"{len(issues)} issue(s) logged")
    
    if logged_items:
        response.append("• WHAT I'VE LOGGED:")
        for item in logged_items:
            response.append(f"  - {item}")
        response.append("")
    
    # === WHAT I NEED (GAPS) ===
    if gaps or any("?" in line or "Missing" in line for line in action_items):
        response.append("• WHAT I NEED:")
        
        # Extract specific gap information
        gap_details = set()
        for line in action_items:
            if "Owner Missing" in line or "Owner: ?" in line:
                gap_details.add("Owner assignments for action items")
            if "Deadline Missing" in line or "Due: ?" in line:
                gap_details.add("Due dates for pending tasks")
        
        if "Decision Maker: ?" in all_text:
            gap_details.add("Decision maker identification")
        
        # Add generic gaps if nothing specific found
        if not gap_details:
            gap_details.add("Additional context from stakeholders")
        
        for gap in sorted(gap_details)[:3]:
            response.append(f"  - {gap}")
        response.append("")
    
    # === SUMMARY LINE ===
    if not context_info and not logged_items:
        response.append("• No specific project data found. Please provide more context.")
    else:
        response.append("• Status summary compiled. Ready to deliver via preferred channel.")
    
    return response