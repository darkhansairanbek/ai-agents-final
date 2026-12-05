
import json

from src.llm_client import create_client, get_model
from src.agent_tools import STATISTICAL_TOOLS
from src.tool_dispatcher import execute_tool
from src.agent_state import AgentState


def run_agent(user_message, max_steps=5, return_state=False):
    client = create_client()
    model = get_model()

    state = AgentState(user_message, max_steps)

    response = client.responses.create(
        model=model,
        input=[
            {
                "role": "developer",
                "content": (
                    "You are a statistical analysis agent. "
                    "Plan the task step by step. "
                    "Select tools based on the user's request "
                    "and previous tool results. "
                    "If a tool fails, consider another valid "
                    "approach or explain why the task cannot "
                    "be completed. Do not invent results."
                )
            },
            {
                "role": "user",
                "content": user_message
            }
        ],
        tools=STATISTICAL_TOOLS,
        tool_choice="auto",
        parallel_tool_calls=False
    )

    for step in range(max_steps):
        function_calls = [
            item for item in response.output
            if item.type == "function_call"
        ]

        if not function_calls:
            answer = response.output_text

            state.finish(
                "completed",
                "Agent returned a final answer"
            )

            if return_state:
                return {
                    "answer": answer,
                    "state": state.to_dict()
                }

            return answer

        tool_outputs = []

        for call in function_calls:
            state.record_tool_call(call.name)

            try:
                result = execute_tool(
                    call.name,
                    call.arguments
                )
            except Exception as error:
                result = {
                    "success": False,
                    "error": str(error)
                }

            state.record_tool_result(
                call.name,
                result
            )

            tool_outputs.append({
                "type": "function_call_output",
                "call_id": call.call_id,
                "output": json.dumps(result)
            })

        response = client.responses.create(
            model=model,
            previous_response_id=response.id,
            input=tool_outputs,
            tools=STATISTICAL_TOOLS,
            tool_choice="auto",
            parallel_tool_calls=False
        )

    state.finish(
        "stopped",
        "Maximum number of execution steps reached"
    )

    answer = (
        "Execution stopped: maximum number "
        "of tool execution steps reached."
    )

    if return_state:
        return {
            "answer": answer,
            "state": state.to_dict()
        }

    return answer
