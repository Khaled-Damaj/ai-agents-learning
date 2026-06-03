# Chatbot

A multi-turn conversational agent that remembers context across messages.

## Learning Objectives

- Maintain conversation history
- Understand multi-turn messaging
- Implement context management
- Build a persistent chat interface

## Project Structure

```
02-chatbot/
├── README.md
├── .env.example
├── pyproject.toml
├── src/
│   ├── __init__.py
│   └── chatbot.py      # Multi-turn conversation
└── tests/
    ├── __init__.py
    └── test_chatbot.py
```

## Setup

1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```

2. Add your API key:
   ```
   ANTHROPIC_API_KEY=sk-ant-...
   ```

3. Install dependencies:
   ```bash
   uv sync
   ```

## Running

```bash
uv run src/chatbot.py
```

## What It Does

The chatbot:
1. Maintains a list of messages
2. Keeps conversation history
3. Sends all previous messages to Claude
4. Claude understands context
5. Responds naturally to follow-ups

## Key Difference from Simple Bot

**Simple Bot:**
```
User: "What is AI?"
Bot: "AI is..."
User: "Tell me more"
Bot: "I don't know what you're asking about"  ← No context!
```

**Chatbot:**
```
User: "What is AI?"
Bot: "AI is..."
User: "Tell me more"
Bot: "As I mentioned, AI is..." ← Has context!
```

## Exercises

### 1. Basic Chat Loop
Implement a chat loop:
```python
messages = []
while True:
    user_input = input("You: ")
    messages.append({"role": "user", "content": user_input})
    
    response = client.chat(messages=messages)
    messages.append({"role": "assistant", "content": response})
    
    print(f"Bot: {response}")
```

### 2. Personality Bot
Give Claude a personality:
```python
system = "You are a pirate captain. Speak with pirate dialect."
response = client.chat(messages=messages, system=system)
```

### 3. Conversation Reset
Allow user to start fresh:
```python
if user_input.lower() == "reset":
    messages = []
    print("Conversation cleared!")
```

### 4. Save Conversations
Save conversation to file:
```python
import json
with open("conversation.json", "w") as f:
    json.dump(messages, f)
```

## Code Pattern

```python
from shared.llm_client import LLMClient

client = LLMClient()
messages = []

while True:
    user_input = input("You: ")
    messages.append({"role": "user", "content": user_input})
    
    response = client.chat(messages=messages)
    messages.append({"role": "assistant", "content": response})
    
    print(f"Bot: {response}")
```

## Understanding Conversation Flow

```
Turn 1:
Input:  [User: "Hello"]
Send:   [User: "Hello"]
Output: [User: "Hello", Assistant: "Hi there!"]

Turn 2:
Input:  [User: "What's your name?"]
Send:   [User: "Hello", Assistant: "Hi there!", User: "What's your name?"]
Output: [+User: "Hello", +Assistant: "Hi there!", +User: "What's your name?", +Assistant: "I'm Claude"]
```

## Tips

- Always show who's speaking
- Keep messages in order
- Use system prompts for personality
- Show token usage to understand costs
- Consider conversation length (costs money!)

## Common Issues

| Problem | Solution |
|---------|----------|
| "Long response is cut off" | Increase `max_tokens` |
| "Chatbot forgets context" | Check messages are being saved |
| "Very slow" | Messages grow—might hit context limits |
| "API errors" | Check you have enough credits |

## Memory Management

**Small Conversations:**
- Keep all history (fine)

**Long Conversations:**
- Delete old messages (save cost)
- Or: Summarize old context
- Or: Use conversation ID to start fresh

```python
# Keep only last 10 messages
if len(messages) > 20:
    messages = messages[-20:]
```

## Advanced Features

- **Summary:** Summarize old conversation
- **Search:** Find past conversations
- **Export:** Save chat as markdown
- **Multi-user:** Different chats per user
- **Embedding:** Search by topic

## Next Steps

- Try different personalities
- Implement conversation saving
- Add command handling (/reset, /help)
- Read about ReAct agents in `/notes/04_react_agents.md`

## Resources

- [Multi-turn Conversations](https://docs.anthropic.com/claude/docs/multi-turn-conversations)
- [Vision-and-Language API](https://docs.anthropic.com/claude/docs/vision)
- [Prompt Engineering Best Practices](https://docs.anthropic.com/claude/docs/prompt-engineering)
