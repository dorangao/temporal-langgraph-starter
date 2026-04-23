from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

from app.models import AgentRequest, AgentResponse


class LLMProvider(ABC):
    @abstractmethod
    async def generate(self, request: AgentRequest) -> AgentResponse:
        raise NotImplementedError


def dump_raw_model(payload: Any) -> dict[str, Any]:
    if hasattr(payload, "model_dump"):
        return payload.model_dump(mode="json")
    if hasattr(payload, "to_dict"):
        return payload.to_dict()
    return {}
