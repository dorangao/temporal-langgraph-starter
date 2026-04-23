from __future__ import annotations

from temporalio import activity

from app.graph.runner import run_agent_graph
from app.models import AgentRequest, AgentResponse


@activity.defn
async def run_langgraph_activity(request_data: dict) -> dict:
    request = AgentRequest.model_validate(request_data)
    response: AgentResponse = await run_agent_graph(request)
    return response.model_dump(mode="json")
