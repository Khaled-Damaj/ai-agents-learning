# ReAct Agent: Reasoning + Acting

## Overview

ReAct = Reasoning + Acting. The agent thinks through a problem, then takes actions (like calling tools).

## Learning Goals

- [ ] Understand agent tools/functions
- [ ] Learn tool calling API
- [ ] Implement a feedback loop
- [ ] Build a reasoning agent

## What You'll Build

An agent that:
1. Reasons about a problem
2. Decides what tool to use
3. Calls the tool
4. Interprets results
5. Continues until problem is solved

## Key Concepts

### Tools (Function Calling)

Tell Claude what tools are available:
```python
tools = [
    {
        "name": "calculator",
        "description": "Perform math calculations",
        "input_schema": {
            "type": "object",
            "properties": {
                "operation": {
                    "type": "string",
                    "description": "add, subtract, multiply, divide"
                },
                "a": {"type": "number"},
                "b": {"type": "number"}
            },
            "required": ["operation", "a", "b"]
        }
    }
]
```

### Requesting Tool Use

```python
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=1024,
    tools=tools,
    messages=[{"role": "user", "content": "What is 5 + 3?"}]
)

# Check if Claude wants to use a tool
for block in response.content:
    if block.type == "tool_use":
        print(f"Tool: {block.name}")
        print(f"Input: {block.input}")
```

### Tool Use Loop

```
1. Send message with tools available
2. Claude decides to use a tool (or not)
3. You execute the tool
4. Send result back to Claude
5. Claude continues reasoning
6. Repeat until it reaches conclusion
```

### Message Flow
```python
messages = [
    {"role": "user", "content": "Calculate 5 * 3"},
]

# Claude's response
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    tools=tools,
    messages=messages
)

# Claude decided to use a tool
messages.append({"role": "assistant", "content": response.content})

# We execute and send result
messages.append({
    "role": "user",
    "content": [
        {
            "type": "tool_result",
            "tool_use_id": "tool_id_123",
            "content": "15"
        }
    ]
})

# Claude continues
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    tools=tools,
    messages=messages
)
```

## Exercises

1. **Simple Tool Use**
   - Implement a calculator tool
   - Let Claude do math

2. **Multi-Step Problem**
   - Give Claude multiple tools
   - See it chain them together

3. **Web Search Tool** (simulated)
   - Implement a fake "search" tool
   - Watch Claude find information

4. **Task Executor**
   - Create tools for common tasks
   - Let Claude decide which to use

## Common Patterns

### Checking for Tool Use
```python
has_tool_use = any(
    block.type == "tool_use" 
    for block in response.content 
    if hasattr(block, "type")
)
```

### Extracting Tool Call
```python
tool_call = None
for block in response.content:
    if hasattr(block, "type") and block.type == "tool_use":
        tool_call = block
        break
```

### Sending Tool Result
```python
messages.append({
    "role": "user",
    "content": [
        {
            "type": "tool_result",
            "tool_use_id": tool_call.id,
            "content": str(result)
        }
    ]
})
```

## Tips

- Start with simple tools
- Claude is good at choosing the right tool
- Tool descriptions matter—be clear
- Always send results back to Claude
- Loop until Claude stops using tools

## Common Issues

**Claude won't use tools**
- Check tool descriptions are clear
- Try simpler prompts first
- Make sure tools are relevant

**Infinite loops**
- Add a max iteration count
- Check if Claude is "done"
- Look for repeated tool calls

**JSON errors**
- Validate tool input schema
- Check Claude's tool arguments
- Print debug info
