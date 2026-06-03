"""Chatbot: Multi-turn conversation agent.

This agent maintains conversation history, so it remembers what you said.

Key Features:
- Maintains message history
- Understands context across turns
- Supports different personalities
- Can reset conversation
"""

import sys
from pathlib import Path

from dotenv import load_dotenv

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from shared.config import load_config
from shared.llm_client import LLMClient


class Chatbot:
    """Simple chatbot with conversation memory."""

    def __init__(self, system_prompt: str = "You are a helpful assistant.", model: str = None):
        """Initialize chatbot.

        Args:
            system_prompt: Instructions for the bot's behavior
            model: Model to use (defaults to config)
        """
        load_dotenv()
        config = load_config()

        self.client = LLMClient(
            api_key=config["api_key"],
            model=model or config["model"],
        )
        self.system_prompt = system_prompt
        self.messages = []

    def chat(self, user_input: str) -> str:
        """Send a message and get a response.

        Args:
            user_input: User's message

        Returns:
            Bot's response
        """
        self.messages.append({"role": "user", "content": user_input})

        response = self.client.chat(
            messages=self.messages,
            system=self.system_prompt,
            max_tokens=1024,
        )

        self.messages.append({"role": "assistant", "content": response})

        return response

    def reset(self):
        """Clear conversation history."""
        self.messages = []

    def print_conversation(self):
        """Print the conversation so far."""
        print("\n" + "=" * 60)
        print("Conversation History:")
        print("=" * 60)
        for msg in self.messages:
            role = msg["role"].upper()
            content = msg["content"]
            print(f"\n{role}:\n{content}")
        print("\n" + "=" * 60)


def main():
    """Run the chatbot interactive loop."""
    print("=" * 60)
    print("Chatbot - Multi-turn Conversation")
    print("=" * 60)
    print("Commands: 'quit' to exit, 'reset' to clear history, 'show' to see conversation")
    print()

    bot = Chatbot(
        system_prompt="You are a friendly and helpful assistant. Be conversational and remember what the user has told you."
    )

    while True:
        try:
            user_input = input("You: ").strip()

            if not user_input:
                continue

            if user_input.lower() == "quit":
                print("Goodbye!")
                break

            if user_input.lower() == "reset":
                bot.reset()
                print("Conversation cleared!")
                continue

            if user_input.lower() == "show":
                bot.print_conversation()
                continue

            response = bot.chat(user_input)
            print(f"\nBot: {response}\n")

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
