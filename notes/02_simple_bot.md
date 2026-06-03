# Simple Bot: Getting Started

## Overview

The simplest agent: send a prompt, get a response. Perfect for learning the basics.

## Learning Goals

- [ ] Understand basic API calls to Claude
- [ ] Learn about prompts and responses
- [ ] Practice with `.env` files and secrets
- [ ] Run your first agent

## What You'll Build

A program that:
1. Takes a user message
2. Sends it to Claude
3. Prints the response

## Key Concepts

### Prompting
```python
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=1024,  # Response length limit
    messages=[
        {"role": "user", "content": "Your question here"}
    ]
)
```

### System Prompts
Tell Claude how to behave:
```python
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=1024,
    system="You are a helpful assistant.",
    messages=[
        {"role": "user", "content": "What is Python?"}
    ]
)
```

### Response Structure
```python
response.content[0].text  # The actual response
response.usage.input_tokens  # Tokens used (cost)
response.usage.output_tokens
```

## Exercises

1. **Hello World Agent**
   - Print a greeting from Claude

2. **Question Answerer**
   - Ask Claude different questions
   - See how it responds

3. **Role Playing**
   - Give Claude different roles (pirate, scientist, etc.)
   - See personality changes

4. **Code Generator**
   - Ask Claude to generate Python code
   - Try running it

## Common Issues

**"API key not found"**
- Make sure `.env` has `ANTHROPIC_API_KEY=your_key_here`
- Check it's not committed to git

**"Module not found"**
- Run `uv sync` to install dependencies
- Make sure you're in the project directory

**Unexpected responses**
- Try a more specific prompt
- Use a system prompt to guide behavior
- Increase max_tokens if response is cut off

## Tips

- Start with simple prompts
- System prompts are powerful—experiment!
- Check token usage to understand costs
- Read Claude's responses carefully—it's very capable
