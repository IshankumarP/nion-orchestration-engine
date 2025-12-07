# l3_agents/LEARNING_IMPROVEMENT/instruction_led_learning.py
def run(dep_outputs):
    """
    Learns SOPs/rules from explicit instructions (mocked persistence).
    """
    learned = []
    learned.append("• Learned SOP: When vendor delays occur, escalate to PM within 24h.")
    learned.append("• Learned Rule: Require owner + due date for any action item.")
    return learned
