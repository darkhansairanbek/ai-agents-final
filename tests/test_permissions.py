
import pytest

from src.permissions import is_tool_allowed
from src.tool_dispatcher import execute_tool, TOOL_FUNCTIONS


def test_binary_ab_test_is_allowed():
    assert is_tool_allowed("binary_ab_test") is True


def test_continuous_ab_test_is_allowed():
    assert is_tool_allowed("continuous_ab_test") is True


def test_practical_significance_is_allowed():
    assert is_tool_allowed("practical_significance") is True


def test_unknown_tool_is_not_allowed():
    assert is_tool_allowed("delete_database") is False


def test_forbidden_tool_raises_permission_error():
    with pytest.raises(PermissionError):
        execute_tool("delete_database", {})


def test_allowed_tool_executes_successfully():
    result = execute_tool(
        "binary_ab_test",
        {
            "successes_a": 100,
            "total_a": 1000,
            "successes_b": 130,
            "total_b": 1000
        }
    )

    assert result["success"] is True


def test_forbidden_tool_never_executes(monkeypatch):
    executed = False

    def dangerous_function(**kwargs):
        nonlocal executed
        executed = True
        return {"deleted": True}

    monkeypatch.setitem(
        TOOL_FUNCTIONS,
        "delete_database",
        dangerous_function
    )

    with pytest.raises(PermissionError):
        execute_tool("delete_database", {})

    assert executed is False


def test_unexpected_arguments_are_rejected():
    with pytest.raises(ValueError, match="Unexpected arguments"):
        execute_tool(
            "binary_ab_test",
            {
                "successes_a": 100,
                "total_a": 1000,
                "successes_b": 130,
                "total_b": 1000,
                "delete_database": True
            }
        )


def test_missing_arguments_are_rejected():
    with pytest.raises(ValueError, match="Missing required arguments"):
        execute_tool(
            "binary_ab_test",
            {
                "successes_a": 100,
                "total_a": 1000
            }
        )
