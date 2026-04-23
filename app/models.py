from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field

ProviderName = Literal["openai", "gemini", "claude"]


class AgentRequest(BaseModel):
    prompt: str
    provider: ProviderName | None = None
    system: str | None = "You are a helpful assistant."
    max_steps: int = Field(default=3, ge=1)


class AgentResponse(BaseModel):
    provider: ProviderName
    output_text: str
    raw: dict[str, Any] = Field(default_factory=dict)
