# main.py

import json
from l1_orchestrator import L1Orchestrator
from l2_coordinator import L2Coordinator
from formatter import format_orchestration_map


def parse_user_request(text):
    """
    Simple intent classifier based on keywords
    """
    text_lower = text.lower()
    
    if "status" in text_lower or "update" in text_lower:
        intent = "STATUS_REQUEST"
    elif "meeting" in text_lower or "transcript" in text_lower:
        intent = "MEETING_SUMMARY"
    elif "risk" in text_lower and "check" in text_lower:
        intent = "RISK_CHECK"
    elif any(kw in text_lower for kw in ["feasible", "feasibility", "can we add", "can we implement"]):
        intent = "FEASIBILITY_REQUEST"
    else:
        intent = "AMBIGUOUS"
    
    return {"content": text, "intent": intent}


def run(text):
    """Main orchestration flow"""
    # Step 1: Parse user request and classify intent
    parsed = parse_user_request(text)
    print(f"[DEBUG] Detected intent: {parsed['intent']}\n")
    
    # Step 2: L1 creates execution plan
    l1 = L1Orchestrator()
    l1_plan = l1.create_plan(parsed)
    
    # Step 3: L2 executes plan and coordinates L3 agents
    l2 = L2Coordinator()
    execution_results = l2.execute(l1_plan)
    
    # Step 4: Format and display orchestration map
    final_output = format_orchestration_map(text, l1_plan, execution_results)
    print(final_output)


def run_test_case(test_case_file, case_number=None):
    """Run specific test case from JSON file"""
    with open(test_case_file) as f:
        test = json.load(f)
    
    print(f"[TEST CASE: {test['test_case_id']}]")
    print(f"Description: {test['description']}\n")
    
    user_request = test["input"]["user_request"]
    run(user_request)


if __name__ == "__main__":
    import sys
    
    # Check if running with test case file
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        test_file = sys.argv[2] if len(sys.argv) > 2 else "tests/test1.json"
        run_test_case(test_file)
    else:
        # Interactive mode
        user_input = input("Enter request: ")
        run(user_input)