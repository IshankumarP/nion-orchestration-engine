# tests/run_all_tests.py

import sys
import os
import json

# Add parent directory to path to import main modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from l1_orchestrator import L1Orchestrator
from l2_coordinator import L2Coordinator
from formatter import format_orchestration_map


def parse_user_request(text):
    """Intent classifier"""
    text_lower = text.lower()
    
    if "status" in text_lower or "what's the" in text_lower:
        return {"content": text, "intent": "STATUS_REQUEST"}
    elif "meeting" in text_lower or "blocked" in text_lower or "bugs" in text_lower:
        return {"content": text, "intent": "MEETING_SUMMARY"}
    elif "risk" in text_lower and "check" in text_lower:
        return {"content": text, "intent": "RISK_CHECK"}
    elif any(kw in text_lower for kw in ["can we", "feasible", "before the", "should we", "prioritize"]):
        return {"content": text, "intent": "FEASIBILITY_REQUEST"}
    else:
        return {"content": text, "intent": "AMBIGUOUS"}


def run_test(test_file_path, output_file_path):
    """Run a single test case and save output"""
    
    # Load test case
    with open(test_file_path, encoding='utf-8') as f:  # ← Add encoding here too
        test_case = json.load(f)
    
    print(f"\n{'='*75}")
    print(f"Running: {test_case['test_case_id']} - {test_case['description']}")
    print(f"{'='*75}\n")
    
    # Extract user content
    user_content = test_case["input"]["content"]
    
    # Run orchestration
    parsed = parse_user_request(user_content)
    
    l1 = L1Orchestrator()
    l1_plan = l1.create_plan(parsed)
    
    l2 = L2Coordinator()
    execution_results = l2.execute(l1_plan)
    
    output = format_orchestration_map(user_content, l1_plan, execution_results)
    
    # Print to console
    print(output)
    
    # Save to file with UTF-8 encoding
    with open(output_file_path, 'w', encoding='utf-8') as f:  # ← FIXED LINE
        f.write(f"Test Case: {test_case['test_case_id']}\n")
        f.write(f"Description: {test_case['description']}\n")
        f.write(f"Input Message: {user_content}\n")
        f.write(f"\n{output}\n")
    
    print(f"\n✓ Output saved to: {output_file_path}\n")


def main():
    """Run all test cases"""
    
    # Create outputs directory if it doesn't exist
    output_dir = "outputs"
    os.makedirs(output_dir, exist_ok=True)
    
    # Test cases
    test_cases = [
        ("tests/test_case_1.json", "outputs/test_case_1_output.txt"),
        ("tests/test_case_2.json", "outputs/test_case_2_output.txt"),
        ("tests/test_case_3.json", "outputs/test_case_3_output.txt"),
        ("tests/test_case_4.json", "outputs/test_case_4_output.txt"),
        ("tests/test_case_5.json", "outputs/test_case_5_output.txt"),
        ("tests/test_case_6.json", "outputs/test_case_6_output.txt"),
    ]
    
    print("\n" + "="*75)
    print("NION ORCHESTRATION ENGINE - TEST SUITE")
    print("="*75)
    
    for test_file, output_file in test_cases:
        if os.path.exists(test_file):
            run_test(test_file, output_file)
        else:
            print(f"⚠ Warning: {test_file} not found, skipping...")
    
    print("\n" + "="*75)
    print("✓ All tests completed! Check the outputs/ directory for results.")
    print("="*75 + "\n")


if __name__ == "__main__":
    main()