"""Tool definitions for ReAct agent."""


def get_tools() -> list[dict]:
    """Get available tools for the agent."""
    return [
        {
            "name": "calculator",
            "description": "Perform arithmetic calculations",
            "input_schema": {
                "type": "object",
                "properties": {
                    "operation": {
                        "type": "string",
                        "enum": ["add", "subtract", "multiply", "divide", "power"],
                        "description": "The operation to perform",
                    },
                    "a": {
                        "type": "number",
                        "description": "First number",
                    },
                    "b": {
                        "type": "number",
                        "description": "Second number",
                    },
                },
                "required": ["operation", "a", "b"],
            },
        },
        {
            "name": "unit_converter",
            "description": "Convert between different units",
            "input_schema": {
                "type": "object",
                "properties": {
                    "value": {
                        "type": "number",
                        "description": "Value to convert",
                    },
                    "from_unit": {
                        "type": "string",
                        "enum": ["celsius", "fahrenheit", "meters", "feet", "kilograms", "pounds"],
                        "description": "Unit to convert from",
                    },
                    "to_unit": {
                        "type": "string",
                        "enum": ["celsius", "fahrenheit", "meters", "feet", "kilograms", "pounds"],
                        "description": "Unit to convert to",
                    },
                },
                "required": ["value", "from_unit", "to_unit"],
            },
        },
        {
            "name": "web_search",
            "description": "Search the web for information (simulated)",
            "input_schema": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "What to search for",
                    },
                },
                "required": ["query"],
            },
        },
    ]


def execute_tool(tool_name: str, tool_input: dict) -> str:
    """Execute a tool and return the result.

    Args:
        tool_name: Name of the tool to execute
        tool_input: Input arguments for the tool

    Returns:
        Result as a string
    """
    if tool_name == "calculator":
        return execute_calculator(tool_input)
    elif tool_name == "unit_converter":
        return execute_unit_converter(tool_input)
    elif tool_name == "web_search":
        return execute_web_search(tool_input)
    else:
        return f"Unknown tool: {tool_name}"


def execute_calculator(inputs: dict) -> str:
    """Execute calculator tool."""
    operation = inputs["operation"]
    a = inputs["a"]
    b = inputs["b"]

    try:
        if operation == "add":
            result = a + b
        elif operation == "subtract":
            result = a - b
        elif operation == "multiply":
            result = a * b
        elif operation == "divide":
            if b == 0:
                return "Error: Cannot divide by zero"
            result = a / b
        elif operation == "power":
            result = a ** b
        else:
            return f"Unknown operation: {operation}"

        return str(result)
    except Exception as e:
        return f"Error: {str(e)}"


def execute_unit_converter(inputs: dict) -> str:
    """Execute unit converter tool."""
    value = inputs["value"]
    from_unit = inputs["from_unit"]
    to_unit = inputs["to_unit"]

    conversions = {
        ("celsius", "fahrenheit"): lambda v: v * 9 / 5 + 32,
        ("fahrenheit", "celsius"): lambda v: (v - 32) * 5 / 9,
        ("meters", "feet"): lambda v: v * 3.28084,
        ("feet", "meters"): lambda v: v / 3.28084,
        ("kilograms", "pounds"): lambda v: v * 2.20462,
        ("pounds", "kilograms"): lambda v: v / 2.20462,
    }

    key = (from_unit, to_unit)
    if from_unit == to_unit:
        return str(value)

    if key in conversions:
        try:
            result = conversions[key](value)
            return f"{value} {from_unit} = {result:.4f} {to_unit}"
        except Exception as e:
            return f"Error: {str(e)}"
    else:
        return f"Conversion not supported: {from_unit} to {to_unit}"


def execute_web_search(inputs: dict) -> str:
    """Execute web search (simulated)."""
    query = inputs["query"]

    simulated_results = {
        "python programming": "Python is a high-level, interpreted programming language. It emphasizes code readability and simplicity.",
        "ai agents": "AI agents are software systems that perceive their environment and take actions to achieve goals.",
        "anthropic": "Anthropic is an AI safety company that develops Claude, a helpful AI assistant.",
        "machine learning": "Machine learning is a subset of AI that enables systems to learn and improve from experience without being explicitly programmed.",
    }

    query_lower = query.lower()
    for key, result in simulated_results.items():
        if key in query_lower:
            return result

    return f"No results found for: {query}. This is a simulated search."
