"""Tests for ReAct agent."""

import pytest

from src.tools import execute_tool, get_tools


class TestTools:
    """Tests for tool execution."""

    def test_get_tools(self):
        """Test that tools are available."""
        tools = get_tools()
        assert len(tools) > 0
        assert any(t["name"] == "calculator" for t in tools)

    def test_calculator_add(self):
        """Test calculator addition."""
        result = execute_tool("calculator", {"operation": "add", "a": 5, "b": 3})
        assert result == "8"

    def test_calculator_multiply(self):
        """Test calculator multiplication."""
        result = execute_tool("calculator", {"operation": "multiply", "a": 5, "b": 3})
        assert result == "15"

    def test_calculator_divide_by_zero(self):
        """Test calculator division by zero."""
        result = execute_tool("calculator", {"operation": "divide", "a": 10, "b": 0})
        assert "Error" in result

    def test_unit_converter_same_unit(self):
        """Test unit conversion (same unit)."""
        result = execute_tool("unit_converter", {"value": 100, "from_unit": "meters", "to_unit": "meters"})
        assert "100" in result

    def test_unit_converter_temp(self):
        """Test temperature conversion."""
        result = execute_tool("unit_converter", {"value": 0, "from_unit": "celsius", "to_unit": "fahrenheit"})
        assert "32" in result

    def test_web_search_available(self):
        """Test web search tool."""
        result = execute_tool("web_search", {"query": "python programming"})
        assert result is not None
        assert len(result) > 0

    def test_unknown_tool(self):
        """Test unknown tool."""
        result = execute_tool("nonexistent", {})
        assert "Unknown tool" in result


class TestAgent:
    """Tests for agent functionality."""

    def test_agent_initialization(self):
        """Test agent can be initialized."""
        from src.agent import ReActAgent

        agent = ReActAgent()
        assert agent.client is not None
        assert agent.tools is not None
        assert len(agent.tools) > 0

    def test_agent_max_iterations(self):
        """Test agent respects max iterations."""
        from src.agent import ReActAgent

        agent = ReActAgent()
        assert agent.max_iterations > 0
