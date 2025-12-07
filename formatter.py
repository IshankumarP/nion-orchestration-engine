# formatter.py

def format_orchestration_map(request, l1_plan, execution_results):
    """
    Formats the complete orchestration map with proper L1→L2→L3 hierarchy
    
    Args:
        request: User's original request text
        l1_plan: List of task dictionaries from L1
        execution_results: List of execution result dictionaries from L2
    """
    lines = []

    # ═══════════════════════════════════════════════════════════
    # HEADER
    # ═══════════════════════════════════════════════════════════
    lines.append("=" * 75)
    lines.append("NION ORCHESTRATION MAP")
    lines.append("=" * 75)
    lines.append("")
    
    # ═══════════════════════════════════════════════════════════
    # USER REQUEST
    # ═══════════════════════════════════════════════════════════
    lines.append("USER REQUEST:")
    lines.append(request)
    lines.append("")
    
    # ═══════════════════════════════════════════════════════════
    # L1 PLAN
    # ═══════════════════════════════════════════════════════════
    lines.append("=" * 75)
    lines.append("L1 PLAN")
    lines.append("=" * 75)
    
    for task in l1_plan:
        task_id = task["id"]
        domain = task["domain"]
        agent = task["agent"]
        purpose = task["purpose"]
        depends_on = task.get("depends_on", [])
        
        # Format task line
        if domain == "CROSS_CUTTING":
            lines.append(f"[{task_id}] → L3:{agent} (Cross-Cutting)")
        else:
            lines.append(f"[{task_id}] → L2:{domain}")
        
        lines.append(f"    Purpose: {purpose}")
        
        if depends_on:
            deps = ", ".join(depends_on)
            lines.append(f"    Depends On: {deps}")
        
        lines.append("")
    
    # ═══════════════════════════════════════════════════════════
    # L2/L3 EXECUTION
    # ═══════════════════════════════════════════════════════════
    lines.append("=" * 75)
    lines.append("L2/L3 EXECUTION")
    lines.append("=" * 75)
    lines.append("")
    
    for result in execution_results:
        if result["type"] == "cross_cutting":
            # Cross-cutting agent (no L2 coordinator)
            lines.extend(format_cross_cutting_execution(result))
        else:
            # L2 coordinated L3 agent
            lines.extend(format_l2_execution(result))
        
        lines.append("")
    
    lines.append("=" * 75)
    
    return "\n".join(lines)


def format_l2_execution(result):
    """
    Format L2 coordinator delegating to L3 agent
    
    Shows:
    [TASK-001] L2:TRACKING_EXECUTION
    └─▶ [TASK-001-A] L3:action_item_extraction
        Status: COMPLETED
        Output:
        • Line 1
        • Line 2
    """
    lines = []
    
    task_id = result["task_id"]
    l2_domain = result["l2_domain"]
    l3_agent = result["l3_agent"]
    output = result["output"]
    
    # L2 header
    lines.append(f"[{task_id}] L2:{l2_domain}")
    
    # L3 agent delegation (using subtask ID like TASK-001-A)
    subtask_id = f"{task_id}-A"
    lines.append(f"└─▶ [{subtask_id}] L3:{l3_agent}")
    lines.append("    Status: COMPLETED")
    lines.append("    Output:")
    
    # Format output lines
    if isinstance(output, list):
        for line in output:
            # Check if line already starts with bullet
            if line.strip().startswith("•"):
                lines.append(f"    {line}")
            else:
                lines.append(f"    • {line}")
    else:
        lines.append(f"    • {output}")
    
    return lines  # THIS WAS MISSING!


def format_cross_cutting_execution(result):
    """
    Format cross-cutting agent execution (no L2 coordinator)
    
    Shows:
    [TASK-004] L3:knowledge_retrieval (Cross-Cutting)
    Status: COMPLETED
    Output:
    • Line 1
    • Line 2
    """
    lines = []
    
    task_id = result["task_id"]
    agent = result["agent"]
    output = result["output"]
    
    lines.append(f"[{task_id}] L3:{agent} (Cross-Cutting)")
    lines.append("    Status: COMPLETED")
    lines.append("    Output:")
    
    # Format output lines
    if isinstance(output, list):
        for line in output:
            # Check if line already starts with bullet
            if line.strip().startswith("•"):
                lines.append(f"    {line}")
            else:
                lines.append(f"    • {line}")
    else:
        lines.append(f"    • {output}")
    
    return lines  # THIS WAS MISSING TOO!