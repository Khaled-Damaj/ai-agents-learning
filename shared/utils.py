"""Utility functions for all projects."""

import json
from typing import Any, Optional


def format_context(context: dict[str, Any]) -> str:
    """Format context dictionary as a readable string.

    Args:
        context: Context dictionary

    Returns:
        Formatted context string
    """
    lines = []
    for key, value in context.items():
        if isinstance(value, list):
            lines.append(f"{key}:")
            for item in value:
                lines.append(f"  - {item}")
        else:
            lines.append(f"{key}: {value}")
    return "\n".join(lines)


def parse_json_response(response: str) -> Optional[dict]:
    """Try to extract and parse JSON from response text.

    Args:
        response: Response text that may contain JSON

    Returns:
        Parsed JSON dict or None if no valid JSON found
    """
    try:
        return json.loads(response)
    except json.JSONDecodeError:
        pass

    try:
        start = response.find("{")
        end = response.rfind("}") + 1
        if start >= 0 and end > start:
            json_str = response[start:end]
            return json.loads(json_str)
    except (json.JSONDecodeError, ValueError):
        pass

    return None


def truncate_text(text: str, max_length: int = 500) -> str:
    """Truncate text to maximum length.

    Args:
        text: Text to truncate
        max_length: Maximum length

    Returns:
        Truncated text with ellipsis if needed
    """
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."


def format_messages_for_display(messages: list[dict]) -> str:
    """Format conversation messages for display.

    Args:
        messages: List of message dictionaries

    Returns:
        Formatted string for display
    """
    lines = []
    for msg in messages:
        role = msg.get("role", "unknown").upper()
        content = msg.get("content", "")
        lines.append(f"\n{role}:\n{content}")
    return "\n".join(lines)
