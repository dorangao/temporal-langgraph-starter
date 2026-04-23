from __future__ import annotations

from collections.abc import Iterable
from typing import Any

from openai import AsyncOpenAI

from app.config import Settings, settings
from app.models import AgentRequest, AgentResponse
from app.providers.base import LLMProvider, dump_raw_model


def _extract_output_text(response: Any) -> str:
    output_text = getattr(response, "output_text", None)
    if output_text:
        return output_text

    parts: list[str] = []
    for output_item in getattr(response, "output", []) or []:
        content_items: Iterable[Any] = getattr(output_item, "content", []) or []
        for content_item in content_items:
            if getattr(content_item, "type", None) == "output_text" and getattr(content_item, "text", None):
                parts.append(content_item.text)
    return "\n".join(parts)


class OpenAIProvider(LLMProvider):
    def __init__(self, app_settings: Settings | None = None) -> None:
        self.settings = app_settings or settings
        self.client = AsyncOpenAI(api_key=self.settings.openai_api_key)

    async def generate(self, request: AgentRequest) -> AgentResponse:
        response = await self.client.responses.create(
            model=self.settings.openai_model,
            instructions=request.system,
            input=request.prompt,
        )
        return AgentResponse(
            provider="openai",
            output_text=_extract_output_text(response),
            raw=dump_raw_model(response),
        )
