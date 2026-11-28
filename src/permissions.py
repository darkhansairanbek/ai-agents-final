ALLOWED_TOOLS = {
    "binary_ab_test",
    "continuous_ab_test",
    "practical_significance"
}


def is_tool_allowed(tool_name):
    return tool_name in ALLOWED_TOOLS