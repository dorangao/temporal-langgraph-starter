from __future__ import annotations

from app.config import Settings, settings as global_settings
from app.providers.base import LLMProvider
from app.providers.claude_provider import ClaudeProvider
from app.providers.gemini_provider import GeminiProvider
from app.providers.openai_provider import OpenAIProvider


class ProviderConfigurationError(RuntimeError):
    """Raised when a requested provider is missing required configuration."""


def get_provider(name: str | None, settings: Settings | None = None) -> LLMProvider:
    app_settings = settings or global_settings
    provider_name = name or app_settings.default_provider

    if provider_name == "openai":
        if not app_settings.openai_api_key:
            raise ProviderConfigurationError("OPENAI_API_KEY is required to use the OpenAI provider.")
        return OpenAIProvider(app_settings)

    if provider_name == "gemini":
        if not app_settings.gemini_api_key:
            raise ProviderConfigurationError("GEMINI_API_KEY is required to use the Gemini provider.")
        return GeminiProvider(app_settings)

    if provider_name == "claude":
        if not app_settings.anthropic_api_key:
            raise ProviderConfigurationError("ANTHROPIC_API_KEY is required to use the Claude provider.")
        return ClaudeProvider(app_settings)

    raise ValueError(f"Unsupported provider: {provider_name}")
