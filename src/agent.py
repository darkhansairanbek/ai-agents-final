
import json

from src.llm_client import create_client, get_model
from src.agent_tools import STATISTICAL_TOOLS
from src.tool_dispatcher import execute_tool


def run_agent(user_message, max_steps=5):
    client = create_client()
    model = get_model()

    response = client.responses.create(
        model=model,
        input=user_message,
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
            return response.output_text

        tool_outputs = []

        for call in function_calls:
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

    return (
        "Execution stopped: maximum number "
        "of tool execution steps reached."
    )
