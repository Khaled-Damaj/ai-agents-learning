"""ReAct Agent: Reasoning and Acting with tools."""

import sys
from pathlib import Path

from dotenv import load_dotenv

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from shared.config import load_config
from shared.llm_client import LLMClient
from src.tools import execute_tool, get_tools


class ReActAgent:
    """Agent that reasons about problems and acts using tools."""

    def __init__(self):
        """Initialize the agent."""
        load_dotenv()
        config = load_config()
        self.client = LLMClient(api_key=config["api_key"], model=config["model"])
        self.tools = get_tools()
        self.messages = []
        self.max_iterations = 10

    def run(self, task: str) -> str:
        """Run the agent to complete a task.

        Args:
            task: The task to complete

        Returns:
            Final answer from the agent
        """
        self.messages = [{"role": "user", "content": task}]
        print(f"\nTask: {task}\n")

        for iteration in range(self.max_iterations):
            print(f"--- Iteration {iteration + 1} ---")

            response = self.client.complete_with_tools(
                prompt=task if iteration == 0 else "",
                tools=self.tools,
                system="You are a helpful assistant. Use tools to solve problems accurately.",
                max_tokens=2048,
            )

            has_tool_use = False
            tool_calls = []

            for block in response[1]:
                has_tool_use = True
                tool_calls.append(block)
                print(f"🔧 Using tool: {block['name']}")
                print(f"   Input: {block['input']}")

            if not has_tool_use:
                print(f"\n✓ Agent complete!")
                print(f"Final answer: {response[0]}")
                return response[0]

            for tool_call in tool_calls:
                result = execute_tool(tool_call["name"], tool_call["input"])
                print(f"   Result: {result}\n")

        return "Max iterations reached without completion"

    def chat_with_tools(self):
        """Interactive chat with tool support."""
        print("=" * 60)
        print("ReAct Agent - Ask me anything!")
        print("I can calculate, convert units, and search.")
        print("Type 'quit' to exit")
        print("=" * 60 + "\n")

        while True:
            user_input = input("You: ").strip()
            if not user_input:
                continue
            if user_input.lower() == "quit":
                break

            result = self.run(user_input)
            print()


def main():
    """Run the ReAct agent demo."""
    agent = ReActAgent()

    print("=" * 60)
    print("ReAct Agent Demo")
    print("=" * 60)

    tasks = [
        "What is 345 * 27 + 100?",
        "Convert 25 celsius to fahrenheit",
        "First, add 100 and 50. Then multiply by 2.",
        "Tell me about AI agents",
    ]

    for i, task in enumerate(tasks[:1], 1):
        print(f"\n{'=' * 60}")
        print(f"Example {i}")
        print(f"{'=' * 60}")
        agent.run(task)

    print("\n" + "=" * 60)
    print("Starting interactive mode...")
    print("=" * 60)
    agent.chat_with_tools()


if __name__ == "__main__":
    main()
