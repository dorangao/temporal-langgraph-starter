from __future__ import annotations

from google import genai
from google.genai import types

from app.config import Settings, settings
from app.models import AgentRequest, AgentResponse
from app.providers.base import LLMProvider, dump_raw_model


class GeminiProvider(LLMProvider):
    def __init__(self, app_settings: Settings | None = None) -> None:
        self.settings = app_settings or settings
        self.client = genai.Client(api_key=self.settings.gemini_api_key)

    async def generate(self, request: AgentRequest) -> AgentResponse:
        config = None
        if request.system:
            config = types.GenerateContentConfig(system_instruction=request.system)

        response = await self.client.aio.models.generate_content(
            model=self.settings.gemini_model,
            contents=request.prompt,
            config=config,
        )
        return AgentResponse(
            provider="gemini",
            output_text=response.text or "",
            raw=dump_raw_model(response),
        )
