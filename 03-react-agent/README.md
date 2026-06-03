# ReAct Agent: Reasoning + Acting

ReAct = Reasoning + Acting. This agent can use tools to accomplish tasks.

## Learning Objectives

- Understand tool calling / function calling
- Implement a reasoning-action loop
- Work with tool definitions
- Build multi-step agents

## Project Structure

```
03-react-agent/
├── README.md
├── .env.example
├── pyproject.toml
├── src/
│   ├── __init__.py
│   ├── tools.py        # Tool definitions
│   └── agent.py        # ReAct agent implementation
└── tests/
    ├── __init__.py
    └── test_agent.py
```

## Setup

1. Copy `.env.example` to `.env` and add your API key
2. Install dependencies: `uv sync`
3. Run: `uv run src/agent.py`

## What It Does

The agent:
1. Receives a task ("Calculate 5 * 3 + 2")
2. Decides which tools to use (calculator)
3. Calls the tool with arguments
4. Gets the result
5. Reasons about the next step
6. Repeats until done

## Tool Calling Basics

### Define a Tool

```python
tools = [
    {
        "name": "calculator",
        "description": "Performs arithmetic operations",
        "input_schema": {
            "type": "object",
            "properties": {
                "operation": {
                    "type": "string",
                    "enum": ["add", "subtract", "multiply", "divide"]
                },
                "a": {"type": "number"},
                "b": {"type": "number"}
            },
            "required": ["operation", "a", "b"]
        }
    }
]
```

### Request Tool Use

```python
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=1024,
    tools=tools,
    messages=[{"role": "user", "content": "What's 5 * 3?"}]
)
```

### Check for Tool Use

```python
for block in response.content:
    if block.type == "tool_use":
        print(f"Claude wants to use: {block.name}")
        print(f"With inputs: {block.input}")
```

### Send Tool Result Back

```python
messages.append({"role": "assistant", "content": response.content})
messages.append({
    "role": "user",
    "content": [
        {
            "type": "tool_result",
            "tool_use_id": tool_id,
            "content": "15"
        }
    ]
})
```

## Exercises

### 1. Simple Tool Use
Implement a calculator tool and let Claude use it.

### 2. Multi-Step Problem
Chain multiple tool calls:
- "Calculate (10 + 5) * 2"

### 3. Multiple Tools
Add more tools:
- Calculator
- Converter (temp, units)
- Lookup (fake Wikipedia)

### 4. Error Handling
What happens if:
- Tool input is invalid?
- Tool execution fails?
- Claude misuses a tool?

## The ReAct Loop

```
User Input
    ↓
Send to Claude (with tools)
    ↓
Claude thinks...
    ↓
Does Claude want tools?
    ├─ No → Return final answer
    └─ Yes → Which tool?
        ↓
    Execute tool
        ↓
    Send result back to Claude
        ↓
    (Loop back)
```

## Code Pattern

```python
def react_agent(task: str, tools: list) -> str:
    messages = [{"role": "user", "content": task}]
    
    max_iterations = 10
    for _ in range(max_iterations):
        response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            tools=tools,
            messages=messages
        )
        
        # Check if Claude is done
        if not any(block.type == "tool_use" for block in response.content):
            return extract_text(response)
        
        # Process tool calls
        messages.append({"role": "assistant", "content": response.content})
        
        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                result = execute_tool(block.name, block.input)
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": result
                })
        
        messages.append({"role": "user", "content": tool_results})
    
    return "Max iterations reached"
```

## Tips

- Start with simple tools
- Test tool execution separately
- Always send results back to Claude
- Set a max iteration limit
- Log what Claude is doing (debug)

## Common Issues

| Problem | Solution |
|---------|----------|
| "Claude won't use tools" | Check tool description is clear |
| "Infinite loop" | Set max iterations, add debug logging |
| "Tool execution errors" | Validate tool inputs first |
| "Wrong answer" | Tool logic may be wrong, not Claude |

## Debugging

Add logging to see what's happening:
```python
print(f"Tool request: {block.name}")
print(f"Tool input: {block.input}")
print(f"Tool result: {result}")
```

## Advanced Ideas

- **Conditional Tools**: Different tools available based on state
- **Tool Composition**: One tool calls another
- **Validation**: Check inputs before execution
- **Async Tools**: Run tools in parallel
- **Caching**: Cache tool results

## Next Steps

- Try the "Boss's Orders" agent for task planning
- Read `/notes/04_react_agents.md`
- Build your own tools
- Combine with chatbot for interactive tool use

## Resources

- [Tool Use Guide](https://docs.anthropic.com/claude/docs/tool-use)
- [Function Calling](https://docs.anthropic.com/claude/docs/functions-and-tool-calling)
- [API Reference - Tools](https://docs.anthropic.com/claude/reference/messages)
