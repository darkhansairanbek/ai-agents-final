
Agent state
 · PY
import json
 
 
class AgentState:
    def __init__(self, goal, max_steps):
        self.goal = goal
        self.max_steps = max_steps
        self.status = "running"
        self.steps = 0
 
        # Plan declared by the model BEFORE execution
        self.declared_plan = []
        # Tools actually called (including rejected attempts)
        self.executed_actions = []
        self.plan_check = None
 
        # Per-call records with status
        self.actions = []
 
        self.tool_results = []
        self.errors = []
        self.trace = []
        self.stop_reason = None
 
    def set_declared_plan(self, plan):
        self.declared_plan = list(plan)
 
        self.trace.append({
            "event": "plan_declared",
            "plan": [step["tool"] for step in self.declared_plan]
        })
 
    def record_plan_check(self, check):
        self.plan_check = check
 
        self.trace.append({
            "event": "plan_check",
            **check
        })
 
    def record_tool_call(self, tool_name, arguments=None):
        self.steps += 1
        self.executed_actions.append(tool_name)
 
        if isinstance(arguments, str):
            try:
                arguments = json.loads(arguments)
            except json.JSONDecodeError:
                arguments = {"raw_arguments": arguments}
 
        self.actions.append({
            "step": self.steps,
            "tool": tool_name,
            "arguments": arguments,
            "status": "pending"
        })
 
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
 
        for action in reversed(self.actions):
            if action["tool"] == tool_name and action["status"] == "pending":
                action["status"] = "completed" if success else "failed"
                break
 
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
 
    def record_replan(self, reason):
        self.trace.append({
            "step": self.steps,
            "event": "replan",
            "reason": reason
        })
 
    def record_replan_applied(self, tool_name, old_arguments, new_arguments):
        """The model changed its call after a failure."""
        self.trace.append({
            "step": self.steps,
            "event": "replan_applied",
            "tool": tool_name,
            "old_arguments": old_arguments,
            "new_arguments": new_arguments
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
            "declared_plan": self.declared_plan,
            "executed_actions": self.executed_actions,
            "plan_check": self.plan_check,
            "actions": self.actions,
            "tool_results": self.tool_results,
            "errors": self.errors,
            "trace": self.trace,
            "stop_reason": self.stop_reason
        }
 