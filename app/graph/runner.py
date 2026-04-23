from __future__ import annotations

from app.config import settings
from app.graph.builder import build_graph
from app.models import AgentRequest, AgentResponse


async def run_agent_graph(request: AgentRequest) -> AgentResponse:
    provider_name = request.provider or settings.default_provider
    graph = build_graph()
    final_state = await graph.ainvoke(
        {
            "prompt": request.prompt,
            "provider": provider_name,
            "system": request.system or "You are a helpful assistant.",
            "step_count": 0,
            "max_steps": request.max_steps,
        }
    )

    return AgentResponse(
        provider=final_state["provider"],
        output_text=final_state.get("output_text", ""),
        raw={"final_state": final_state},
    )
