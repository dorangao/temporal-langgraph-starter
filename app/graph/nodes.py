from __future__ import annotations

from typing import Literal

from app.models import AgentRequest
from app.providers.registry import get_provider


async def call_model_node(state: dict) -> dict:
    provider = get_provider(state["provider"])
    result = await provider.generate(
        AgentRequest(
            prompt=state["prompt"],
            provider=state["provider"],
            system=state["system"],
            max_steps=state["max_steps"],
        )
    )
    return {
        "provider": result.provider,
        "output_text": result.output_text,
        "step_count": state["step_count"] + 1,
        "done": True,
    }


def should_continue(state: dict) -> Literal["call_model", "end"]:
    if state.get("done"):
        return "end"
    if state["step_count"] >= state["max_steps"]:
        return "end"
    return "call_model"
