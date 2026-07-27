from metagpt.configs.llm_config import LLMType
from metagpt.openrouter import build_openrouter_config
from metagpt.provider.openai_api import OpenAILLM


def test_build_openrouter_config_from_env(monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", "test-key")
    monkeypatch.setenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")
    monkeypatch.setenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
    monkeypatch.setenv("OPENROUTER_HTTP_REFERER", "https://example.com")
    monkeypatch.setenv("OPENROUTER_TITLE", "MetaGPT Demo")

    config = build_openrouter_config()

    assert config.api_type == LLMType.OPENROUTER
    assert config.api_key == "test-key"
    assert config.model == "openai/gpt-4o-mini"
    assert config.base_url == "https://openrouter.ai/api/v1"
    assert config.extra_headers["HTTP-Referer"] == "https://example.com"
    assert config.extra_headers["X-Title"] == "MetaGPT Demo"

    llm = OpenAILLM(config)
    assert llm.aclient is not None
