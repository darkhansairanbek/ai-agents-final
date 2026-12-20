
Grounding
 · PY
import json
import math
import re
 
_TOKEN = re.compile(r"\d+(?:[.,]\d+)*")
 
 
def _numbers_from_text(text):
    """Numbers the user wrote, plus value/100 so '2%' matches 0.02."""
    values = set()
 
    for token in _TOKEN.findall(text or ""):
        for candidate in {token.replace(",", ""), token.replace(",", ".")}:
            try:
                value = float(candidate)
            except ValueError:
                continue
            values.update({value, value / 100})
 
    return values
 
 
def _numbers_from_results(tool_results):
    """Numbers produced by earlier successful tools (and x100 variants)."""
    values = set()
 
    for item in tool_results:
        if item.get("success") is not True:
            continue
 
        for value in (item.get("result") or {}).values():
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                continue
            values.update({value, abs(value), value * 100})
 
    return values
 
 
def _is_grounded(value, allowed):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
 
    return any(
        math.isclose(value, known, rel_tol=1e-6, abs_tol=1e-9)
        for known in allowed
    )
 
 
def check_grounding(tool_name, arguments, user_message, tool_results):
    """
    Block numbers the model invented. Returns an error string or None.
 
    practical_significance needs a threshold that the USER gave and an
    observed effect that comes from the user or from an earlier tool.
    """
    if tool_name != "practical_significance":
        return None
 
    if isinstance(arguments, str):
        try:
            arguments = json.loads(arguments)
        except json.JSONDecodeError:
            return None
 
    if not isinstance(arguments, dict):
        return None
 
    user_numbers = _numbers_from_text(user_message)
    result_numbers = _numbers_from_results(tool_results)
 
    minimum = arguments.get("minimum_effect")
    if not _is_grounded(minimum, user_numbers):
        return (
            f"minimum_effect={minimum} was not provided by the user. "
            "Ask the user for the minimum practical effect."
        )
 
    observed = arguments.get("observed_effect")
    if not _is_grounded(observed, user_numbers | result_numbers):
        return (
            f"observed_effect={observed} does not come from the user's "
            "message or from a previous tool result."
        )
 
    return None
 