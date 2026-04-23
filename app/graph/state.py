from __future__ import annotations

from typing import NotRequired, TypedDict

from app.models import ProviderName


class AgentState(TypedDict):
    prompt: str
    provider: ProviderName
    system: str
    step_count: int
    max_steps: int
    output_text: NotRequired[str]
    done: NotRequired[bool]
