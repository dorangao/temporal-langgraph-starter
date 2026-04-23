from __future__ import annotations

import os

from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()


class Settings(BaseModel):
    temporal_server: str = "localhost:7233"
    temporal_namespace: str = "default"
    temporal_task_queue: str = "agent-task-queue"

    openai_api_key: str | None = None
    gemini_api_key: str | None = None
    anthropic_api_key: str | None = None

    openai_model: str = "gpt-5.4-mini"
    gemini_model: str = "gemini-2.5-flash"
    claude_model: str = "claude-sonnet-4-6"
    default_provider: str = "openai"

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            temporal_server=os.getenv("TEMPORAL_SERVER", cls.model_fields["temporal_server"].default),
            temporal_namespace=os.getenv("TEMPORAL_NAMESPACE", cls.model_fields["temporal_namespace"].default),
            temporal_task_queue=os.getenv("TEMPORAL_TASK_QUEUE", cls.model_fields["temporal_task_queue"].default),
            openai_api_key=os.getenv("OPENAI_API_KEY"),
            gemini_api_key=os.getenv("GEMINI_API_KEY"),
            anthropic_api_key=os.getenv("ANTHROPIC_API_KEY"),
            openai_model=os.getenv("OPENAI_MODEL", cls.model_fields["openai_model"].default),
            gemini_model=os.getenv("GEMINI_MODEL", cls.model_fields["gemini_model"].default),
            claude_model=os.getenv("CLAUDE_MODEL", cls.model_fields["claude_model"].default),
            default_provider=os.getenv("DEFAULT_PROVIDER", cls.model_fields["default_provider"].default),
        )


settings = Settings.from_env()
