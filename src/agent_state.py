
import json


class AgentState:
    def __init__(self, goal, max_steps):
        self.goal = goal
        self.max_steps = max_steps
        self.status = "running"
        self.steps = 0
        self.planned_actions = []
        self.tool_results = []
        self.errors = []
        self.trace = []
        self.stop_reason = None

    def record_tool_call(self, tool_name, arguments=None):
        self.steps += 1
        self.planned_actions.append(tool_name)

        if isinstance(arguments, str):
            try:
                arguments = json.loads(arguments)
            except json.JSONDecodeError:
                arguments = {"raw_arguments": arguments}

        self.trace.append({
            "step": self.steps,
            "event": "tool_call",
            "goal": self.goal,
            "tool": tool_name,
            "arguments": arguments
        })

    def record_tool_result(self, tool_name, result):
        self.tool_results.append(result)

        success = result.get("success", False)

        self.trace.append({
            "step": self.steps,
            "event": "tool_result",
            "tool": tool_name,
            "outcome": "success" if success else "failure",
            "success": success
        })

        if not success:
            self.errors.append({
                "tool": tool_name,
                "error": result.get("error", "Unknown error")
            })

    def finish(self, status, reason):
        self.status = status
        self.stop_reason = reason

        self.trace.append({
            "event": "agent_stopped",
            "status": status,
            "reason": reason
        })

    def to_dict(self):
        return {
            "goal": self.goal,
            "status": self.status,
            "steps": self.steps,
            "max_steps": self.max_steps,
            "planned_actions": self.planned_actions,
            "tool_results": self.tool_results,
            "errors": self.errors,
            "trace": self.trace,
            "stop_reason": self.stop_reason
        }
