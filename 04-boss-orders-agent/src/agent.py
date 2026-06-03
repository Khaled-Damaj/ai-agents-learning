"""Boss's Orders Agent: Task planning and execution orchestration."""

import sys
from pathlib import Path

from dotenv import load_dotenv

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from shared.config import load_config
from shared.llm_client import LLMClient
from src.executor import TaskExecutor
from src.planner import TaskPlanner


class BossOrdersAgent:
    """Agent that plans and executes complex workflows."""

    def __init__(self):
        """Initialize the agent."""
        load_dotenv()
        config = load_config()

        self.client = LLMClient(api_key=config["api_key"], model=config["model"])
        self.planner = TaskPlanner(self.client)
        self.executor = TaskExecutor(self.client)

    def run(self, goal: str) -> dict:
        """Execute a goal by planning and running tasks.

        Args:
            goal: The goal to accomplish

        Returns:
            Dictionary with plan, results, and summary
        """
        print("\n" + "=" * 60)
        print(f"Goal: {goal}")
        print("=" * 60)

        print("\n📋 Planning tasks...")
        tasks = self.planner.plan(goal)

        print(f"✓ Found {len(tasks)} tasks\n")
        for i, task in enumerate(tasks, 1):
            print(f"  {i}. {task.name}")
            if task.description:
                print(f"     {task.description}")
            if task.prerequisites:
                print(f"     Prerequisites: {', '.join(task.prerequisites)}")

        print("\n" + "=" * 60)
        print("Executing tasks...")
        print("=" * 60)

        results = []
        context = ""

        for i, task in enumerate(tasks, 1):
            print(f"\n[{i}/{len(tasks)}] Executing: {task.name}")

            result = self.executor.execute(
                task_name=task.name,
                task_description=task.description,
                context=context,
            )

            task.result = result
            results.append(result)

            print(f"✓ Complete")

            if i < len(tasks):
                context += f"\nTask '{task.name}' completed with result:\n{result[:500]}...\n"

        print("\n" + "=" * 60)
        print("Summary")
        print("=" * 60)
        print(f"Goal: {goal}")
        print(f"Tasks completed: {len(tasks)}")
        print(f"Status: ✓ Complete")

        return {
            "goal": goal,
            "tasks": tasks,
            "results": results,
            "status": "complete",
        }

    def run_interactive(self):
        """Run in interactive mode."""
        print("=" * 60)
        print("Boss's Orders Agent - Workflow Orchestration")
        print("Tell me your goal and I'll break it into tasks and execute them")
        print("Type 'quit' to exit")
        print("=" * 60 + "\n")

        while True:
            try:
                goal = input("Your goal: ").strip()
                if not goal:
                    continue
                if goal.lower() == "quit":
                    break

                result = self.run(goal)
                print(f"\n📊 Final result summary:")
                for task in result["tasks"]:
                    print(f"  ✓ {task.name}")

            except KeyboardInterrupt:
                print("\nInterrupted. Goodbye!")
                break
            except Exception as e:
                print(f"Error: {e}")


def main():
    """Run demo of the Boss's Orders Agent."""
    agent = BossOrdersAgent()

    print("\n" + "=" * 60)
    print("Boss's Orders Agent - Demo")
    print("=" * 60)

    goal = "Write a brief guide about Python for beginners"

    result = agent.run(goal)

    print("\n" + "=" * 60)
    print("First task result (excerpt):")
    print("=" * 60)
    if result["results"]:
        print(result["results"][0][:500])
        print("...")

    print("\n" + "=" * 60)
    print("Starting interactive mode...")
    print("=" * 60)

    agent.run_interactive()


if __name__ == "__main__":
    main()
