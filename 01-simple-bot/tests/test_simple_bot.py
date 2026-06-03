"""Tests for simple bot module."""

import os

import pytest

from shared.config import load_config
from shared.llm_client import LLMClient


def test_config_loads():
    """Test that config loads from environment."""
    config = load_config(".env.example")
    assert config is not None


def test_llm_client_initialization():
    """Test LLM client can be initialized."""
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if api_key:
        client = LLMClient(api_key=api_key)
        assert client.client is not None
        assert client.model is not None


def test_basic_completion():
    """Test a basic LLM completion (requires valid API key)."""
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        pytest.skip("ANTHROPIC_API_KEY not set")

    client = LLMClient(api_key=api_key)
    response = client.complete(
        prompt="What is 2+2?",
        max_tokens=100,
    )

    assert response is not None
    assert len(response) > 0
    assert isinstance(response, str)


def test_completion_with_system_prompt():
    """Test completion with system prompt (requires valid API key)."""
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        pytest.skip("ANTHROPIC_API_KEY not set")

    client = LLMClient(api_key=api_key)
    response = client.complete(
        prompt="What do you think about Python?",
        system="You are a pirate. Speak like a pirate.",
        max_tokens=200,
    )

    assert response is not None
    assert len(response) > 0
