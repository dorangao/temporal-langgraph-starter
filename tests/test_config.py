from __future__ import annotations

from app.config import Settings
from app.providers.registry import ProviderConfigurationError, get_provider


def test_settings_uses_openai_as_default_provider() -> None:
    settings = Settings()
    assert settings.default_provider == "openai"


def test_get_provider_raises_for_unknown_provider() -> None:
    try:
        get_provider("unknown", settings=Settings())
    except ValueError as exc:
        assert "Unsupported provider" in str(exc)
    else:
        raise AssertionError("Expected ValueError for unsupported provider")


def test_get_provider_requires_api_key_for_selected_provider() -> None:
    settings = Settings(openai_api_key=None)

    try:
        get_provider("openai", settings=settings)
    except ProviderConfigurationError as exc:
        assert "OPENAI_API_KEY" in str(exc)
    else:
        raise AssertionError("Expected ProviderConfigurationError when the API key is missing")
