from types import SimpleNamespace

from src import agent


def make_response(response_id, output=None, output_text=""):
    return SimpleNamespace(
        id=response_id,
        output=output or [],
        output_text=output_text
    )


def test_agent_replans_after_tool_failure(monkeypatch):
    first_response = make_response(
        "response-1",
        output=[
            SimpleNamespace(
                type="function_call",
                name="binary_ab_test",
                arguments="{}",
                call_id="call-1"
            )
        ]
    )

    second_response = make_response(
        "response-2",
        output=[],
        output_text="The analysis could not be completed."
    )

    responses = [first_response, second_response]
    calls = []

    class FakeResponses:
        def create(self, **kwargs):
            calls.append(kwargs)
            return responses.pop(0)

    fake_client = SimpleNamespace(
        responses=FakeResponses()
    )

    monkeypatch.setattr(
        agent,
        "create_client",
        lambda: fake_client
    )

    monkeypatch.setattr(
        agent,
        "get_model",
        lambda: "test-model"
    )

    monkeypatch.setattr(
        agent,
        "execute_tool",
        lambda name, arguments: {
            "tool_name": name,
            "success": False,
            "validated_arguments": {},
            "error": "Bad data"
        }
    )

    result = agent.run_agent(
        "Run A/B test",
        return_state=True
    )

    state = result["state"]

    events = [
        item["event"]
        for item in state["trace"]
    ]

    assert events == [
        "tool_call",
        "tool_result",
        "replan",
        "agent_stopped"
    ]

    assert state["plan"][0]["status"] == "failed"
    assert state["errors"][0]["error"] == "Bad data"

    assert len(calls) == 2
    assert calls[1]["previous_response_id"] == "response-1"