"""Configuration management for all projects."""

import os
from pathlib import Path

from dotenv import load_dotenv


def load_config(env_file: str = ".env") -> dict:
    """Load configuration from environment file.

    Args:
        env_file: Path to .env file

    Returns:
        Dictionary of configuration values
    """
    env_path = Path(env_file)
    if env_path.exists():
        load_dotenv(env_path)
    elif Path(f"../{env_file}").exists():
        load_dotenv(f"../{env_file}")

    return {
        "api_key": os.getenv("ANTHROPIC_API_KEY"),
        "model": os.getenv("MODEL", "claude-3-5-sonnet-20241022"),
        "debug": os.getenv("DEBUG", "false").lower() == "true",
    }


def get_api_key() -> str:
    """Get API key from environment.

    Returns:
        Anthropic API key

    Raises:
        ValueError: If API key not found
    """
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY not set. Please add it to your .env file.")
    return api_key
