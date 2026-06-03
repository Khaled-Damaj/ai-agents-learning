"""LLM client wrapper for Anthropic API."""

import os
from typing import Optional

from anthropic import Anthropic


class LLMClient:
    """Wrapper around Anthropic's Claude API for easier use."""

    def __init__(self, api_key: Optional[str] = None, model: str = "claude-3-5-sonnet-20241022"):
        """Initialize the LLM client.

        Args:
            api_key: Anthropic API key (defaults to ANTHROPIC_API_KEY env var)
            model: Model to use (defaults to Claude 3.5 Sonnet)
        """
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY not found in environment or arguments")

        self.client = Anthropic(api_key=self.api_key)
        self.model = model

    def complete(
        self,
        prompt: str,
        system: Optional[str] = None,
        max_tokens: int = 1024,
    ) -> str:
        """Get a completion from the LLM.

        Args:
            prompt: The user prompt
            system: Optional system prompt
            max_tokens: Maximum tokens in response

        Returns:
            The model's response text
        """
        messages = [{"role": "user", "content": prompt}]

        kwargs = {
            "model": self.model,
            "max_tokens": max_tokens,
            "messages": messages,
        }

        if system:
            kwargs["system"] = system

        response = self.client.messages.create(**kwargs)
        return response.content[0].text

    def chat(
        self,
        messages: list[dict],
        system: Optional[str] = None,
        max_tokens: int = 1024,
    ) -> str:
        """Have a multi-turn conversation.

        Args:
            messages: List of message dicts with 'role' and 'content'
            system: Optional system prompt
            max_tokens: Maximum tokens in response

        Returns:
            The model's response text
        """
        kwargs = {
            "model": self.model,
            "max_tokens": max_tokens,
            "messages": messages,
        }

        if system:
            kwargs["system"] = system

        response = self.client.messages.create(**kwargs)
        return response.content[0].text

    def complete_with_tools(
        self,
        prompt: str,
        tools: list[dict],
        system: Optional[str] = None,
        max_tokens: int = 2048,
    ) -> tuple[str, list[dict]]:
        """Get a completion with tool use capability.

        Args:
            prompt: The user prompt
            tools: List of tool definitions
            system: Optional system prompt
            max_tokens: Maximum tokens in response

        Returns:
            Tuple of (response_text, tool_calls)
        """
        messages = [{"role": "user", "content": prompt}]

        kwargs = {
            "model": self.model,
            "max_tokens": max_tokens,
            "messages": messages,
            "tools": tools,
        }

        if system:
            kwargs["system"] = system

        response = self.client.messages.create(**kwargs)

        response_text = ""
        tool_calls = []

        for block in response.content:
            if hasattr(block, "text"):
                response_text = block.text
            elif block.type == "tool_use":
                tool_calls.append({
                    "id": block.id,
                    "name": block.name,
                    "input": block.input,
                })

        return response_text, tool_calls
