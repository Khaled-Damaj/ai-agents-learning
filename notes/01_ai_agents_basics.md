# AI Agents Basics

## What is an AI Agent?

An AI agent is a program that:
1. Observes the world through sensors/input
2. Reasons about situations
3. Takes actions to achieve goals
4. Learns from outcomes

## Key Concepts

### 1. Agents vs Regular Programs

**Regular Program:**
- Fixed logic: if A then do B
- No reasoning or learning
- Deterministic

**AI Agent:**
- Uses an LLM to reason
- Adapts based on context
- Can handle novel situations

### 2. LLM (Large Language Model)

An LLM is a neural network trained on vast amounts of text. It can:
- Answer questions
- Generate text
- Solve problems with reasoning
- Use tools and APIs

### 3. Prompting

The art of getting good results from an LLM. Key ideas:
- **Clarity**: Be specific about what you want
- **Context**: Provide relevant information
- **Format**: Show examples of desired output
- **System Prompt**: Set the agent's role/personality

Example:
```
System: You are a helpful assistant.
User: What is 2+2?
Response: 2+2 equals 4.
```

### 4. Agent Architecture

```
Input
  ↓
[Perception] → Understand the situation
  ↓
[Reasoning] → Think about what to do
  ↓
[Action] → Execute decision
  ↓
[Learning] → Remember outcomes
  ↓
Output
```

## Simple vs Complex Agents

### Simple Agent
- Single LLM call with prompt
- No memory or context
- Good for one-off tasks

### Complex Agent
- Multiple LLM calls
- Maintains conversation memory
- Uses tools and external APIs
- Plans and executes sequences
- Learns from failures

## Agent Frameworks

Common approaches:
- **Chatbot**: Multi-turn conversation with context
- **ReAct**: Reasoning and Acting with tools
- **Planning**: Break tasks into subtasks
- **RAG**: Retrieve documents, then answer questions

## Basic Workflow

```python
from anthropic import Anthropic

client = Anthropic()

# Single message
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "What is 2+2?"}
    ]
)
print(response.content[0].text)
```

## Next Steps

1. Start with Simple Bot to learn basic LLM calling
2. Move to Chatbot to learn conversation management
3. Explore ReAct for tool integration
4. Master planning and RAG for complex tasks

## Resources

- [Anthropic Docs](https://docs.anthropic.com/)
- [Claude API Guide](https://docs.anthropic.com/claude/reference/getting-started-with-the-api)
- [Prompt Engineering Guide](https://docs.anthropic.com/claude/docs/prompt-engineering)
