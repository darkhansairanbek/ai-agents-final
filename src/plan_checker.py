import json
from collections import Counter

from src.permissions import ALLOWED_TOOLS
from src.api_guard import call_with_retry, ApiUnavailableError

PLAN_INSTRUCTIONS = (
    "You are the planner of a statistical analysis agent. "
    "Return ONLY JSON: {\"steps\": [{\"tool\": <name>, \"purpose\": <short text>}]}. "
    "Allowed tools: binary_ab_test, continuous_ab_test, practical_significance. "
    "Use only the tools the request needs, in execution order. "
    "If the request needs no tool, return {\"steps\": []}."
)

MAX_PLAN_STEPS = 10


def parse_plan(text):
    """Turn the planner's JSON into [{'tool','purpose'}]; [] if invalid."""
    text = (text or "").strip()

    if text.startswith("```"):
        text = text.strip("`")
        text = text[text.find("{"):] if "{" in text else text

    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return []

    steps = data.get("steps") if isinstance(data, dict) else None
    if not isinstance(steps, list):
        return []

    plan = []
    for step in steps[:MAX_PLAN_STEPS]:
        tool = step.get("tool") if isinstance(step, dict) else step
        if tool in ALLOWED_TOOLS:
            purpose = step.get("purpose", "") if isinstance(step, dict) else ""
            plan.append({"tool": tool, "purpose": str(purpose)[:200]})

    return plan


def request_plan(client, model, user_message):
    """Ask the model for a plan BEFORE any tool is executed."""
    try:
        response = call_with_retry(
            lambda: client.responses.create(
                model=model,
                input=[
                    {"role": "developer", "content": PLAN_INSTRUCTIONS},
                    {"role": "user", "content": user_message},
                ],
            )
        )
    except ApiUnavailableError:
        return []

    return parse_plan(response.output_text or "")


def _consume(sequence, counts):
    counts = dict(counts)
    result = []
    for item in sequence:
        if counts.get(item, 0) > 0:
            result.append(item)
            counts[item] -= 1
    return result


def compare_plan(declared, executed):
    """Compare the declared plan with the tools actually called."""
    planned = [s["tool"] if isinstance(s, dict) else s for s in declared]
    executed = list(executed)

    if not planned:
        return {"declared": False}

    common = Counter(planned) & Counter(executed)

    return {
        "declared": True,
        "followed": planned == executed,
        "missing": list((Counter(planned) - Counter(executed)).elements()),
        "unplanned": list((Counter(executed) - Counter(planned)).elements()),
        "order_ok": _consume(planned, common) == _consume(executed, common),
    }
