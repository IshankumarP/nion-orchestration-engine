# l3_agents/COMMUNICATION_COLLABORATION/message_delivery.py
def run(dep_outputs):
    """
    Simulates message delivery; infers best channel and recipients.
    """
    total_len = sum(len(s) for s in dep_outputs or [])
    channel = "Slack" if total_len < 200 else "Email"
    recipients = ["Project Manager", "Tech Lead"]
    return [
        "• Message dispatched successfully",
        f"• Channel: {channel}",
        f"• Recipients: {', '.join(recipients)}",
        "• DeliveryStatus: Sent"
    ]
