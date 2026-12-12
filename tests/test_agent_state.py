
from src.agent_state import AgentState


def test_initial_state():
    state = AgentState("Run A/B test", 5)

    assert state.status == "running"
    assert state.steps == 0


def test_record_tool_call():
    state = AgentState("Run A/B test", 5)

    state.record_tool_call("binary_ab_test")

    assert state.steps == 1
    assert state.planned_actions == ["binary_ab_test"]


def test_record_tool_call_with_arguments():
    state = AgentState("Run A/B test", 5)

    state.record_tool_call(
        "binary_ab_test",
        '{"control_conversions": 100}'
    )

    event = state.trace[0]

    assert event["goal"] == "Run A/B test"
    assert event["tool"] == "binary_ab_test"
    assert event["arguments"]["control_conversions"] == 100


def test_successful_result():
    state = AgentState("Run A/B test", 5)

    state.record_tool_result(
        "binary_ab_test",
        {"success": True, "result": {}}
    )

    assert len(state.tool_results) == 1
    assert state.errors == []


def test_failed_result():
    state = AgentState("Run A/B test", 5)

    state.record_tool_result(
        "binary_ab_test",
        {"success": False, "error": "Bad data"}
    )

    assert len(state.errors) == 1


def test_finish():
    state = AgentState("Run A/B test", 5)

    state.finish("stopped", "Maximum steps reached")

    assert state.status == "stopped"
    assert state.stop_reason == "Maximum steps reached"


def test_execution_trace():
    state = AgentState("Run A/B test", 5)

    state.record_tool_call("binary_ab_test")
    state.record_tool_result(
        "binary_ab_test",
        {"success": True}
    )
    state.finish("completed", "Goal completed")

    events = [item["event"] for item in state.trace]

    assert events == [
        "tool_call",
        "tool_result",
        "agent_stopped"
    ]


def test_tool_result_trace_outcome():
    state = AgentState("Run A/B test", 5)

    state.record_tool_result(
        "binary_ab_test",
        {"success": False, "error": "Bad data"}
    )

    assert state.trace[0]["outcome"] == "failure"












def test_plan_tracks_successful_action():
    state = AgentState("Run A/B test", 5)

    state.record_tool_call(
        "binary_ab_test",
        {"control_conversions": 100}
    )

    state.record_tool_result(
        "binary_ab_test",
        {"success": True, "result": {}}
    )

    assert len(state.plan) == 1
    assert state.plan[0]["tool"] == "binary_ab_test"
    assert state.plan[0]["status"] == "completed"


def test_plan_tracks_failed_action():
    state = AgentState("Run A/B test", 5)

    state.record_tool_call("binary_ab_test")

    state.record_tool_result(
        "binary_ab_test",
        {"success": False, "error": "Bad data"}
    )

    assert state.plan[0]["status"] == "failed"


def test_record_replan():
    state = AgentState("Run A/B test", 5)

    state.record_replan("Previous tool failed")

    assert state.trace[-1]["event"] == "replan"
    assert state.trace[-1]["reason"] == "Previous tool failed"


def test_replan_after_failed_action():
    state = AgentState("Run A/B test", 5)

    state.record_tool_call("binary_ab_test")
    state.record_tool_result(
        "binary_ab_test",
        {"success": False, "error": "Bad data"}
    )
    state.record_replan("Previous tool failed")

    events = [item["event"] for item in state.trace]

    assert events == [
        "tool_call",
        "tool_result",
        "replan"
    ]
    assert state.plan[0]["status"] == "failed"
