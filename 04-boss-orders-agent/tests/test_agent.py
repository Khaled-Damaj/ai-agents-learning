"""Tests for Boss's Orders Agent."""

import pytest

from src.planner import Task, TaskPlanner
from src.executor import TaskExecutor


class TestTask:
    """Tests for Task class."""

    def test_task_creation(self):
        """Test task creation."""
        task = Task(name="Test", description="A test task")
        assert task.name == "Test"
        assert task.description == "A test task"
        assert not task.completed

    def test_task_with_prerequisites(self):
        """Test task with prerequisites."""
        task = Task(
            name="Task B",
            description="Depends on Task A",
            prerequisites=["Task A"],
        )
        assert "Task A" in task.prerequisites

    def test_task_completion(self):
        """Test marking task complete."""
        task = Task(name="Test", description="A test")
        task.completed = True
        task.result = "Done!"
        assert task.completed
        assert task.result == "Done!"


class TestTaskPlanner:
    """Tests for task planning."""

    def test_planner_initialization(self):
        """Test planner can be initialized."""
        from shared.llm_client import LLMClient
        import os

        if os.getenv("ANTHROPIC_API_KEY"):
            client = LLMClient()
            planner = TaskPlanner(client)
            assert planner.client is not None

    def test_task_parsing_simple(self):
        """Test parsing simple task list."""
        from shared.llm_client import LLMClient
        import os

        if not os.getenv("ANTHROPIC_API_KEY"):
            pytest.skip("ANTHROPIC_API_KEY not set")

        client = LLMClient()
        planner = TaskPlanner(client)

        response = "1. First task\n2. Second task\n3. Third task"
        tasks = planner._parse_tasks(response)

        assert len(tasks) >= 1
        assert all(isinstance(t, Task) for t in tasks)


class TestTaskExecutor:
    """Tests for task execution."""

    def test_executor_initialization(self):
        """Test executor can be initialized."""
        from shared.llm_client import LLMClient
        import os

        if os.getenv("ANTHROPIC_API_KEY"):
            client = LLMClient()
            executor = TaskExecutor(client)
            assert executor.client is not None

    @pytest.mark.skipif(
        not __import__("os").getenv("ANTHROPIC_API_KEY"),
        reason="ANTHROPIC_API_KEY not set",
    )
    def test_execute_simple_task(self):
        """Test executing a simple task."""
        from shared.llm_client import LLMClient

        client = LLMClient()
        executor = TaskExecutor(client)

        result = executor.execute(
            task_name="Math",
            task_description="What is 2 + 2?",
        )

        assert result is not None
        assert len(result) > 0


class TestBossOrdersAgent:
    """Tests for the agent."""

    def test_agent_initialization(self):
        """Test agent can be initialized."""
        from src.agent import BossOrdersAgent

        agent = BossOrdersAgent()
        assert agent.client is not None
        assert agent.planner is not None
        assert agent.executor is not None
