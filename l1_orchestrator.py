# l1_orchestrator.py

class L1Orchestrator:

    def __init__(self):
        self.intent_map = {
            "STATUS_REQUEST": self.plan_status_request,
            "MEETING_SUMMARY": self.plan_meeting_summary,
            "RISK_CHECK": self.plan_risk_check,
            "FEASIBILITY_REQUEST": self.plan_feasibility_request,
            "AMBIGUOUS": self.plan_ambiguous,
        }

    def create_plan(self, parsed_request):
        request_type = parsed_request["intent"]
        content = parsed_request["content"]

        if request_type not in self.intent_map:
            raise ValueError("Unknown intent type sent to L1.")

        return self.intent_map[request_type](content)

    # ══════════════════════════════════════════════════════════
    # HELPER: Create task with proper structure
    # ══════════════════════════════════════════════════════════
    def _create_task(self, task_id, domain, agent, purpose, inputs, depends_on=None):
        """Creates a properly structured task object"""
        return {
            "id": task_id,
            "domain": domain,
            "agent": agent,
            "purpose": purpose,
            "inputs": inputs,
            "depends_on": depends_on or []
        }

    # ══════════════════════════════════════════════════════════
    # STATUS REQUEST
    # ══════════════════════════════════════════════════════════
    def plan_status_request(self, content):
        tasks = []
        
        tasks.append(self._create_task(
            "TASK-001", "CROSS_CUTTING", "knowledge_retrieval",
            "Retrieve project context and current status",
            [content]
        ))
        
        tasks.append(self._create_task(
            "TASK-002", "TRACKING_EXECUTION", "action_item_extraction",
            "Extract action items from status request",
            [content]
        ))
        
        tasks.append(self._create_task(
            "TASK-003", "TRACKING_EXECUTION", "risk_extraction",
            "Extract and assess risks",
            [content]
        ))
        
        tasks.append(self._create_task(
            "TASK-004", "COMMUNICATION_COLLABORATION", "qna",
            "Formulate status response",
            [content],
            depends_on=["TASK-001", "TASK-002", "TASK-003"]
        ))
        
        tasks.append(self._create_task(
            "TASK-005", "CROSS_CUTTING", "evaluation",
            "Validate response quality",
            [],
            depends_on=["TASK-004"]
        ))
        
        tasks.append(self._create_task(
            "TASK-006", "COMMUNICATION_COLLABORATION", "message_delivery",
            "Deliver status update",
            [],
            depends_on=["TASK-005"]
        ))
        
        return tasks

    # ══════════════════════════════════════════════════════════
    # MEETING SUMMARY
    # ══════════════════════════════════════════════════════════
    def plan_meeting_summary(self, content):
        tasks = []
        
        tasks.append(self._create_task(
            "TASK-001", "COMMUNICATION_COLLABORATION", "meeting_attendance",
            "Process meeting transcript",
            [content]
        ))
        
        tasks.append(self._create_task(
            "TASK-002", "TRACKING_EXECUTION", "action_item_extraction",
            "Extract action items from meeting",
            [content]
        ))
        
        tasks.append(self._create_task(
            "TASK-003", "TRACKING_EXECUTION", "issue_extraction",
            "Extract issues mentioned in meeting",
            [content]
        ))
        
        tasks.append(self._create_task(
            "TASK-004", "TRACKING_EXECUTION", "risk_extraction",
            "Extract risks from meeting discussion",
            [content]
        ))
        
        tasks.append(self._create_task(
            "TASK-005", "COMMUNICATION_COLLABORATION", "report_generation",
            "Generate meeting summary report",
            [content],
            depends_on=["TASK-001", "TASK-002", "TASK-003", "TASK-004"]
        ))
        
        tasks.append(self._create_task(
            "TASK-006", "CROSS_CUTTING", "evaluation",
            "Validate summary quality",
            [],
            depends_on=["TASK-005"]
        ))
        
        return tasks

    # ══════════════════════════════════════════════════════════
    # RISK CHECK
    # ══════════════════════════════════════════════════════════
    def plan_risk_check(self, content):
        tasks = []
        
        tasks.append(self._create_task(
            "TASK-001", "TRACKING_EXECUTION", "risk_extraction",
            "Extract risks from request",
            [content]
        ))
        
        tasks.append(self._create_task(
            "TASK-002", "TRACKING_EXECUTION", "risk_tracking",
            "Check status of existing risks",
            [content]
        ))
        
        tasks.append(self._create_task(
            "TASK-003", "COMMUNICATION_COLLABORATION", "qna",
            "Formulate risk analysis response",
            [content],
            depends_on=["TASK-001", "TASK-002"]
        ))
        
        tasks.append(self._create_task(
            "TASK-004", "CROSS_CUTTING", "evaluation",
            "Validate risk assessment",
            [],
            depends_on=["TASK-003"]
        ))
        
        return tasks

    # ══════════════════════════════════════════════════════════
    # FEASIBILITY REQUEST
    # ══════════════════════════════════════════════════════════
    def plan_feasibility_request(self, content):
        tasks = []
        
        tasks.append(self._create_task(
            "TASK-001", "CROSS_CUTTING", "knowledge_retrieval",
            "Retrieve project timeline and capacity data",
            [content]
        ))
        
        tasks.append(self._create_task(
            "TASK-002", "TRACKING_EXECUTION", "action_item_extraction",
            "Extract action items from feasibility request",
            [content]
        ))
        
        tasks.append(self._create_task(
            "TASK-003", "TRACKING_EXECUTION", "risk_extraction",
            "Extract risks from scope change",
            [content]
        ))
        
        tasks.append(self._create_task(
            "TASK-004", "TRACKING_EXECUTION", "decision_extraction",
            "Extract decision needed",
            [content]
        ))
        
        tasks.append(self._create_task(
            "TASK-005", "COMMUNICATION_COLLABORATION", "qna",
            "Formulate gap-aware feasibility response",
            [content],
            depends_on=["TASK-001", "TASK-002", "TASK-003", "TASK-004"]
        ))
        
        tasks.append(self._create_task(
            "TASK-006", "CROSS_CUTTING", "evaluation",
            "Validate response before sending",
            [],
            depends_on=["TASK-005"]
        ))
        
        tasks.append(self._create_task(
            "TASK-007", "COMMUNICATION_COLLABORATION", "message_delivery",
            "Send response to requester",
            [],
            depends_on=["TASK-006"]
        ))
        
        return tasks

    # ══════════════════════════════════════════════════════════
    # AMBIGUOUS REQUEST
    # ══════════════════════════════════════════════════════════
    def plan_ambiguous(self, content):
        tasks = []
        
        tasks.append(self._create_task(
            "TASK-001", "CROSS_CUTTING", "knowledge_retrieval",
            "Attempt to retrieve any relevant context",
            [content]
        ))
        
        tasks.append(self._create_task(
            "TASK-002", "COMMUNICATION_COLLABORATION", "qna",
            "Request clarification from user",
            [content],
            depends_on=["TASK-001"]
        ))
        
        tasks.append(self._create_task(
            "TASK-003", "CROSS_CUTTING", "evaluation",
            "Validate clarification request",
            [],
            depends_on=["TASK-002"]
        ))
        
        return tasks