# l2_coordinator.py

import importlib

class L2Coordinator:

    def __init__(self):
        self.domain_map = {
            "TRACKING_EXECUTION": {
                "action_item_extraction": "l3_agents.TRACKING_EXECUTION.action_item_extraction",
                "action_item_validation": "l3_agents.TRACKING_EXECUTION.action_item_validation",
                "action_item_tracking": "l3_agents.TRACKING_EXECUTION.action_item_tracking",
                "risk_extraction": "l3_agents.TRACKING_EXECUTION.risk_extraction",
                "risk_tracking": "l3_agents.TRACKING_EXECUTION.risk_tracking",
                "issue_extraction": "l3_agents.TRACKING_EXECUTION.issue_extraction",
                "issue_tracking": "l3_agents.TRACKING_EXECUTION.issue_tracking",
                "decision_extraction": "l3_agents.TRACKING_EXECUTION.decision_extraction",
                "decision_tracking": "l3_agents.TRACKING_EXECUTION.decision_tracking",
            },
            "COMMUNICATION_COLLABORATION": {
                "qna": "l3_agents.COMMUNICATION_COLLABORATION.qna",
                "report_generation": "l3_agents.COMMUNICATION_COLLABORATION.report_generation",
                "message_delivery": "l3_agents.COMMUNICATION_COLLABORATION.message_delivery",
                "meeting_attendance": "l3_agents.COMMUNICATION_COLLABORATION.meeting_attendance",
            },
            "LEARNING_IMPROVEMENT": {
                "instruction_led_learning": "l3_agents.LEARNING_IMPROVEMENT.instruction_led_learning",
            },
        }

        self.cross_cutting = {
            "knowledge_retrieval": "l3_agents.CROSS_CUTTING.knowledge_retrieval",
            "evaluation": "l3_agents.CROSS_CUTTING.evaluation",
        }

    def load_agent(self, module_path):
        """Load agent function from module path"""
        mod = importlib.import_module(module_path)
        return mod.run

    def execute(self, l1_plan):
        """
        Execute L1 plan and return structured results showing L2→L3 hierarchy
        """
        execution_results = []

        for task in l1_plan:
            task_id = task["id"]
            domain = task["domain"]
            agent = task["agent"]
            inputs = task.get("inputs", [])

            # Determine if cross-cutting or domain-specific
            is_cross_cutting = (domain == "CROSS_CUTTING")

            if is_cross_cutting:
                # Cross-cutting agents execute directly (no L2 coordinator)
                module_path = self.cross_cutting[agent]
                agent_fn = self.load_agent(module_path)
                output = agent_fn(inputs)
                
                execution_results.append({
                    "task_id": task_id,
                    "type": "cross_cutting",
                    "agent": agent,
                    "inputs": inputs,
                    "output": output
                })
            else:
                # L2 domain coordinates L3 agent
                if agent not in self.domain_map[domain]:
                    raise ValueError(f"Agent '{agent}' not in domain '{domain}'")
                
                module_path = self.domain_map[domain][agent]
                agent_fn = self.load_agent(module_path)
                output = agent_fn(inputs)
                
                execution_results.append({
                    "task_id": task_id,
                    "type": "l2_coordinated",
                    "l2_domain": domain,
                    "l3_agent": agent,
                    "inputs": inputs,
                    "output": output
                })

        return execution_results