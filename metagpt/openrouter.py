#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""OpenRouter configuration helper."""

import os
from typing import Dict

from metagpt.configs.llm_config import LLMConfig, LLMType


def build_openrouter_config() -> LLMConfig:
    """Build an OpenRouter LLMConfig from environment variables."""
    api_key = os.getenv("OPENROUTER_API_KEY", "")
    model = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")
    base_url = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")

    extra_headers: Dict[str, str] = {}
    http_referer = os.getenv("OPENROUTER_HTTP_REFERER")
    title = os.getenv("OPENROUTER_TITLE")
    if http_referer:
        extra_headers["HTTP-Referer"] = http_referer
    if title:
        extra_headers["X-Title"] = title

    return LLMConfig(
        api_type=LLMType.OPENROUTER,
        api_key=api_key,
        model=model,
        base_url=base_url,
        extra_headers=extra_headers,
    )
