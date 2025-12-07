def run(dep_outputs):
    """
    Validates action items have owner and due date.
    Expects dep_outputs to contain lines beginning with '• Action'
    """
    outputs = []
    for line in dep_outputs:
        if line.startswith("• Action"):
            missing = []
            if "Owner:" not in line:
                missing.append("owner")
            if "Due:" not in line:
                missing.append("due_date")
            if missing:
                outputs.append(f"• VALIDATION: {line} — Missing: {', '.join(missing)}")
            else:
                outputs.append(f"• VALIDATION: {line} — OK")
    if not outputs:
        outputs.append("• VALIDATION: No action items found.")
    return outputs
