# Chatbot: Multi-Turn Conversations

## Overview

Extend Simple Bot to support multi-turn conversations. The agent remembers previous messages and maintains context.

## Learning Goals

- [ ] Understand conversation history
- [ ] Implement message memory
- [ ] Manage conversation state
- [ ] Handle long conversations

## What You'll Build

A chatbot that:
1. Maintains conversation history
2. Remembers previous context
3. Responds naturally to follow-ups
4. Can be reset

## Key Concepts

### Conversation History
The trick: keep appending messages to a list
```python
messages = []

# First turn
messages.append({"role": "user", "content": "Hello"})
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=1024,
    messages=messages
)
messages.append({"role": "assistant", "content": response.content[0].text})

# Second turn - history is included!
messages.append({"role": "user", "content": "What's your name?"})
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=1024,
    messages=messages
)
```

### Why This Works

Claude reads the ENTIRE conversation. It understands:
- What was asked before
- What it said before
- Context from previous turns

### Message Format
```python
{
    "role": "user",      # or "assistant"
    "content": "text"
}
```

## Exercises

1. **Simple Chatbot**
   - Loop for user input
   - Maintain history
   - Print responses

2. **Personality Chatbot**
   - Use system prompt for personality
   - Try different characters
   - See how it changes responses

3. **Context Aware Chat**
   - Give Claude background info
   - See it use context in responses

4. **Conversation Reset**
   - Clear history when user says "reset"
   - Start fresh conversation

## Challenges

**Token Limits**
- Long conversations use many tokens
- Solution: Implement message summarization
- Or: Keep only recent messages

**Cost**
- Each message is sent to API
- Solution: Cache summaries of old conversation
- Or: Use cheaper model for certain turns

**Memory Size**
- Python list grows with every message
- Solution: Implement rolling history (keep last N)

## Tips

- Always show who's speaking (User/Bot)
- Add timestamps to see conversation flow
- Try system prompts like "You are a pirate"
- Implement a way to save/load conversations

## Code Pattern

```python
def chat_loop(system_prompt: str):
    messages = []
    
    while True:
        user_input = input("You: ")
        if user_input.lower() == "quit":
            break
        
        messages.append({"role": "user", "content": user_input})
        
        response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            system=system_prompt,
            messages=messages
        )
        
        assistant_message = response.content[0].text
        messages.append({"role": "assistant", "content": assistant_message})
        
        print(f"Bot: {assistant_message}\n")
```
