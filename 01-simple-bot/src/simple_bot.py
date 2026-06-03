"""Simple Bot: Your first AI agent.

This is the simplest possible agent:
1. Take a prompt
2. Send to Claude
3. Print response
"""

import sys
from pathlib import Path

from dotenv import load_dotenv

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from shared.config import load_config
from shared.llm_client import LLMClient


def main():
    """Run the simple bot."""
    load_dotenv()
    config = load_config()

    client = LLMClient(api_key=config["api_key"], model=config["model"])

    print("=" * 60)
    print("Simple Bot - Ask me anything!")
    print("=" * 60)

    prompt = "What is an AI agent? Explain it in 2-3 sentences for a beginner."

    print(f"\nUser: {prompt}\n")

    response = client.complete(
        prompt=prompt,
        system="You are a helpful assistant explaining AI concepts clearly.",
        max_tokens=1024,
    )

    print(f"Bot: {response}\n")

    print("=" * 60)

    try_more = input("Would you like to try another prompt? (y/n): ")

    if try_more.lower() == "y":
        while True:
            user_input = input("\nYour prompt: ")
            if user_input.lower() == "quit":
                break

            response = client.complete(
                prompt=user_input,
                system="You are a helpful and friendly assistant.",
                max_tokens=1024,
            )

            print(f"\nBot: {response}\n")


if __name__ == "__main__":
    main()
