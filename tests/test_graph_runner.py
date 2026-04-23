from __future__ import annotations

from app.graph.runner import run_agent_graph
from app.models import AgentRequest, AgentResponse


class FakeProvider:
    async def generate(self, request: AgentRequest) -> AgentResponse:
        return AgentResponse(
            provider=request.provider or "openai",
            output_text=f"echo:{request.prompt}",
            raw={"source": "fake"},
        )


async def test_run_agent_graph_returns_provider_output(monkeypatch) -> None:
    monkeypatch.setattr("app.graph.nodes.get_provider", lambda name: FakeProvider())

    result = await run_agent_graph(
        AgentRequest(
            prompt="hello world",
            provider="openai",
            system="You are helpful.",
            max_steps=1,
        )
    )

    assert result.provider == "openai"
    assert result.output_text == "echo:hello world"
    assert result.raw["final_state"]["done"] is True
