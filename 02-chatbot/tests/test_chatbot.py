"""Tests for chatbot module."""

import os

import pytest

from shared.llm_client import LLMClient


class TestChatbot:
    """Tests for chatbot functionality."""

    def test_chatbot_initialization(self):
        """Test chatbot can be initialized."""
        from src.chatbot import Chatbot

        bot = Chatbot()
        assert bot.messages == []
        assert bot.system_prompt is not None

    def test_chatbot_reset(self):
        """Test conversation reset."""
        from src.chatbot import Chatbot

        bot = Chatbot()
        bot.messages = [{"role": "user", "content": "Hello"}]
        bot.reset()
        assert bot.messages == []

    def test_conversation_message_format(self):
        """Test message format in conversation."""
        from src.chatbot import Chatbot

        bot = Chatbot()
        bot.messages.append({"role": "user", "content": "Test message"})

        assert len(bot.messages) == 1
        assert bot.messages[0]["role"] == "user"
        assert bot.messages[0]["content"] == "Test message"

    def test_multi_turn_conversation(self):
        """Test multi-turn conversation structure."""
        from src.chatbot import Chatbot

        bot = Chatbot()

        bot.messages.append({"role": "user", "content": "Hello"})
        bot.messages.append({"role": "assistant", "content": "Hi there!"})
        bot.messages.append({"role": "user", "content": "How are you?"})

        assert len(bot.messages) == 3
        assert bot.messages[0]["role"] == "user"
        assert bot.messages[1]["role"] == "assistant"
        assert bot.messages[2]["role"] == "user"

    @pytest.mark.skipif(
        not os.getenv("ANTHROPIC_API_KEY"),
        reason="ANTHROPIC_API_KEY not set",
    )
    def test_chat_response(self):
        """Test actual chat response (requires API key)."""
        from src.chatbot import Chatbot

        bot = Chatbot()
        response = bot.chat("What is 2+2?")

        assert response is not None
        assert len(response) > 0
        assert len(bot.messages) == 2

    @pytest.mark.skipif(
        not os.getenv("ANTHROPIC_API_KEY"),
        reason="ANTHROPIC_API_KEY not set",
    )
    def test_context_awareness(self):
        """Test that bot maintains context (requires API key)."""
        from src.chatbot import Chatbot

        bot = Chatbot()

        bot.chat("My name is Alice")
        response = bot.chat("What is my name?")

        assert response is not None
        assert "alice" in response.lower() or "alice" in response

    def test_custom_system_prompt(self):
        """Test bot with custom personality."""
        from src.chatbot import Chatbot

        system = "You are a pirate."
        bot = Chatbot(system_prompt=system)

        assert bot.system_prompt == system
