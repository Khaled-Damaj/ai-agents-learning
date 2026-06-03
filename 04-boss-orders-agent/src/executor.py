"""Task executor: Execute individual tasks."""

from shared.llm_client import LLMClient


class TaskExecutor:
    """Executes individual tasks."""

    def __init__(self, client: LLMClient):
        """Initialize executor.

        Args:
            client: LLM client to use
        """
        self.client = client

    def execute(self, task_name: str, task_description: str, context: str = "") -> str:
        """Execute a single task.

        Args:
            task_name: Name of the task
            task_description: Description of what to do
            context: Additional context (e.g., previous task results)

        Returns:
            Task result/output
        """
        prompt = f"""
Execute this task:

Task Name: {task_name}
Task Description: {task_description}

Context from previous tasks:
{context if context else "None"}

Provide a clear, complete result for this task.
"""

        response = self.client.complete(
            prompt=prompt,
            system="You are a helpful assistant executing specific tasks. Be thorough and clear.",
            max_tokens=2048,
        )

        return response

    def verify(self, task_name: str, task_description: str, result: str) -> bool:
        """Verify that a task was completed successfully.

        Args:
            task_name: Name of the task
            task_description: Description of the task
            result: The result produced

        Returns:
            True if task appears complete, False otherwise
        """
        prompt = f"""
Verify if this task was completed successfully:

Task: {task_name}
Description: {task_description}

Result provided:
{result}

Did the result fully address the task? Answer with just "yes" or "no".
"""

        response = self.client.complete(
            prompt=prompt,
            system="You are a quality assurance expert. Be critical but fair.",
            max_tokens=10,
        )

        return "yes" in response.lower()
