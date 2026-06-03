# Simple Bot

The simplest AI agent: send a prompt to Claude, get a response back.

## Learning Objectives

- Get your first Claude API response
- Understand the message format
- Learn about system prompts
- Practice working with environment variables

## Project Structure

```
01-simple-bot/
├── README.md
├── .env.example          # Copy to .env and add your key
├── pyproject.toml        # Project dependencies
├── src/
│   ├── __init__.py
│   └── simple_bot.py     # Main agent code
└── tests/
    ├── __init__.py
    └── test_simple_bot.py
```

## Setup

1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```

2. Add your Anthropic API key to `.env`:
   ```
   ANTHROPIC_API_KEY=sk-ant-...
   ```

3. Install dependencies:
   ```bash
   uv sync
   ```

## Running

```bash
uv run src/simple_bot.py
```

## What It Does

The bot:
1. Creates a prompt
2. Sends it to Claude
3. Prints the response

## Exercises

### 1. Hello World
Modify the prompt to ask Claude for a greeting.

### 2. Ask Questions
Ask Claude different types of questions:
- Math: "What is 2+2?"
- Trivia: "When was Python created?"
- Creative: "Write a haiku about coding"

### 3. Use System Prompts
Change Claude's personality:
```python
response = client.complete(
    prompt="What do you think about Python?",
    system="You are a pirate. Speak like a pirate."
)
```

### 4. Control Response Length
Try different `max_tokens` values:
- Small (100): Short, concise
- Large (2000): Long, detailed

## Code Pattern

```python
from shared.llm_client import LLMClient

client = LLMClient()

response = client.complete(
    prompt="What is an AI agent?",
    system="You are a helpful assistant.",
    max_tokens=1024
)

print(response)
```

## Understanding the Response

```python
response = "The text from Claude"

# The response is plain text
# It contains what Claude generated
# Read it and understand the answer
```

## Tips

- Start with simple prompts
- Use system prompts to guide behavior
- Experiment with different topics
- Check your API key is working first

## Common Issues

| Problem | Solution |
|---------|----------|
| "API key not found" | Check `.env` has your key |
| "Module not found" | Run `uv sync` first |
| "Response is truncated" | Increase `max_tokens` |
| "Same response every time" | Try different prompts |

## Next Steps

- Read about chatbots in `/notes/03_chatbot.md`
- Try the Chatbot project in `02-chatbot/`
- Experiment with different system prompts
- Understand token counting (see `.usage`)

## Resources

- [Anthropic API Docs](https://docs.anthropic.com/)
- [Message API Reference](https://docs.anthropic.com/claude/reference/messages)
- [Prompt Engineering Tips](https://docs.anthropic.com/claude/docs/prompt-engineering)
