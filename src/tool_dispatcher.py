
import json
import inspect

from src.permissions import is_tool_allowed
from src.tools.binary_ab_test import calculate_binary_ab_test
from src.tools.continuous_ab_test import calculate_continuous_ab_test
from src.tools.practical_significance import evaluate_practical_significance


TOOL_FUNCTIONS = {
    "binary_ab_test": calculate_binary_ab_test,
    "continuous_ab_test": calculate_continuous_ab_test,
    "practical_significance": evaluate_practical_significance,
}


def execute_tool(tool_name, arguments):
    if not is_tool_allowed(tool_name):
        raise PermissionError(
            f"Permission denied for tool: {tool_name}"
        )

    if tool_name not in TOOL_FUNCTIONS:
        raise ValueError(f"Unknown tool: {tool_name}")

    if isinstance(arguments, str):
        try:
            arguments = json.loads(arguments)
        except json.JSONDecodeError as error:
            raise ValueError("Invalid JSON arguments") from error

    if not isinstance(arguments, dict):
        raise ValueError("Tool arguments must be a JSON object")

    function = TOOL_FUNCTIONS[tool_name]
    signature = inspect.signature(function)

    expected = set(signature.parameters)
    received = set(arguments)

    unexpected = received - expected
    if unexpected:
        raise ValueError(
            f"Unexpected arguments: {sorted(unexpected)}"
        )

    required = {
        name
        for name, parameter in signature.parameters.items()
        if parameter.default is inspect.Parameter.empty
    }

    missing = required - received
    if missing:
        raise ValueError(
            f"Missing required arguments: {sorted(missing)}"
        )

    try:
        result = function(**arguments)
        return {
            "tool_name": tool_name,
            "success": True,
            "result": result
        }
    except (TypeError, ValueError) as error:
        return {
            "tool_name": tool_name,
            "success": False,
            "error": str(error)
        }
