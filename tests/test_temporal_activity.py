from __future__ import annotations

from app.models import AgentResponse
from app.temporal.activities import run_langgraph_activity


async def test_run_langgraph_activity_returns_serializable_response(monkeypatch) -> None:
    async def fake_run_agent_graph(_request):
        return AgentResponse(
            provider="openai",
            output_text="durable result",
            raw={"final_state": {"done": True}},
        )

    monkeypatch.setattr("app.temporal.activities.run_agent_graph", fake_run_agent_graph)

    result = await run_langgraph_activity(
        {
            "prompt": "why does durability help?",
            "provider": "openai",
            "system": "You are helpful.",
            "max_steps": 1,
        }
    )

    assert result["provider"] == "openai"
    assert result["output_text"] == "durable result"
