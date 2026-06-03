"""Task planner: Break goals into subtasks."""

import re

from shared.llm_client import LLMClient


class Task:
    """Represents a single task."""

    def __init__(self, name: str, description: str, prerequisites: list[str] = None):
        """Initialize a task.

        Args:
            name: Task name
            description: Task description
            prerequisites: Tasks that must be completed first
        """
        self.name = name
        self.description = description
        self.prerequisites = prerequisites or []
        self.completed = False
        self.result = None

    def __repr__(self):
        """String representation."""
        return f"Task({self.name})"


class TaskPlanner:
    """Plans tasks from a goal."""

    def __init__(self, client: LLMClient):
        """Initialize planner.

        Args:
            client: LLM client to use
        """
        self.client = client

    def plan(self, goal: str) -> list[Task]:
        """Break a goal into tasks.

        Args:
            goal: The goal to accomplish

        Returns:
            List of tasks to complete
        """
        prompt = f"""
You are a task planning expert. Break down this goal into specific, actionable tasks.

Goal: {goal}

Provide a numbered list of tasks. For each task, provide:
1. Task name
2. Description
3. Prerequisites (other tasks it depends on, if any)

Format each task like this:
1. Task Name: <name>
   Description: <description>
   Prerequisites: None (or task names)

Think step by step and be thorough.
"""

        response = self.client.complete(
            prompt=prompt,
            system="You are an expert project manager. Break goals into clear, executable tasks.",
            max_tokens=2048,
        )

        return self._parse_tasks(response)

    def _parse_tasks(self, response: str) -> list[Task]:
        """Parse tasks from LLM response.

        Args:
            response: The LLM response text

        Returns:
            List of parsed tasks
        """
        tasks = []
        current_task = None

        lines = response.split("\n")
        for line in lines:
            line = line.strip()

            if not line:
                continue

            if re.match(r"^\d+\.", line):
                if current_task:
                    tasks.append(current_task)

                match = re.match(r"^\d+\.\s*(.+?):\s*(.+)$", line)
                if match:
                    name = match.group(2) if match.group(1).lower() == "task name" else match.group(1)
                    current_task = Task(name=name, description="")
                else:
                    parts = line.split(".", 1)
                    if len(parts) > 1:
                        current_task = Task(name=parts[1].strip(), description="")

            elif line.startswith("Description:"):
                if current_task:
                    current_task.description = line.replace("Description:", "").strip()

            elif line.startswith("Prerequisites:"):
                if current_task:
                    prereq_str = line.replace("Prerequisites:", "").strip()
                    if prereq_str.lower() != "none":
                        prerequisites = [p.strip() for p in prereq_str.split(",")]
                        current_task.prerequisites = prerequisites

        if current_task:
            tasks.append(current_task)

        return tasks if tasks else self._simple_parse_tasks(response)

    def _simple_parse_tasks(self, response: str) -> list[Task]:
        """Simple fallback task parsing.

        Args:
            response: The LLM response text

        Returns:
            List of parsed tasks
        """
        tasks = []
        lines = response.split("\n")

        for line in lines:
            line = line.strip()
            if re.match(r"^\d+\.", line):
                name = re.sub(r"^\d+\.\s*", "", line)
                tasks.append(Task(name=name, description=name))

        return tasks
