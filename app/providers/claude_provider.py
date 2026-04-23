from __future__ import annotations

from anthropic import AsyncAnthropic

from app.config import Settings, settings
from app.models import AgentRequest, AgentResponse
from app.providers.base import LLMProvider, dump_raw_model


class ClaudeProvider(LLMProvider):
    def __init__(self, app_settings: Settings | None = None) -> None:
        self.settings = app_settings or settings
        self.client = AsyncAnthropic(api_key=self.settings.anthropic_api_key)

    async def generate(self, request: AgentRequest) -> AgentResponse:
        response = await self.client.messages.create(
            model=self.settings.claude_model,
            system=request.system or "You are a helpful assistant.",
            max_tokens=1024,
            messages=[{"role": "user", "content": request.prompt}],
        )

        text_parts = [block.text for block in response.content if getattr(block, "type", None) == "text"]
        return AgentResponse(
            provider="claude",
            output_text="".join(text_parts),
            raw=dump_raw_model(response),
        )
