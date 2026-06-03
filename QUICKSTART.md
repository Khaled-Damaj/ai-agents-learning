# Quick Start Guide

Get up and running with the AI Agents Learning workspace in 5 minutes.

## Prerequisites

- Python 3.11 or higher
- `uv` package manager (install: https://docs.astral.sh/uv/)
- Anthropic API key (get one: https://console.anthropic.com/)

## Step 1: Get Your API Key

1. Go to https://console.anthropic.com/
2. Sign up or log in
3. Click "API Keys" in the left menu
4. Create a new API key
5. Copy it (you'll need it soon)

## Step 2: Set Up Your First Project

### Simple Bot (Recommended for beginners)

```bash
# Navigate to the project
cd 01-simple-bot

# Create environment file
cp .env.example .env

# Edit .env and add your API key
# On Windows (PowerShell):
notepad .env
# Or use your favorite editor and add:
# ANTHROPIC_API_KEY=sk-ant-your-key-here

# Install dependencies
uv sync

# Run the project
uv run src/simple_bot.py
```

## Step 3: Try Interactive Mode

Most projects support interactive mode. After the demo runs, you can:
- Type your own prompts
- See how the agent responds
- Type `quit` to exit

## Projects Overview

### 1. **Simple Bot** (Start here!)
- One LLM call and response
- Best for: Learning the basics
- Time: 5 minutes
- Difficulty: Easy

### 2. **Chatbot**
- Multi-turn conversations
- Best for: Understanding conversation memory
- Time: 10 minutes
- Difficulty: Easy

### 3. **ReAct Agent**
- Tool use and reasoning
- Best for: Learning agent decision-making
- Time: 15 minutes
- Difficulty: Medium

### 4. **Boss's Orders Agent**
- Task planning and execution
- Best for: Complex workflow orchestration
- Time: 20 minutes
- Difficulty: Hard

### 5. **RAG Agent**
- Knowledge retrieval
- Best for: Building knowledge-based QA
- Time: 20 minutes
- Difficulty: Hard

## Running All Projects

```bash
# Simple Bot
cd 01-simple-bot && uv run src/simple_bot.py

# Chatbot
cd ../02-chatbot && uv run src/chatbot.py

# ReAct Agent
cd ../03-react-agent && uv run src/agent.py

# Boss's Orders Agent
cd ../04-boss-orders-agent && uv run src/agent.py

# RAG Agent
cd ../05-rag-agent && uv run src/agent.py
```

## Recommended Learning Path

1. **Day 1**: Simple Bot
   - Understand basic API calls
   - Learn about prompts
   - Experiment with different questions

2. **Day 2**: Chatbot
   - Understand multi-turn conversations
   - Try different personalities
   - Build conversation history

3. **Day 3**: ReAct Agent
   - Learn tool calling
   - Understand agent loops
   - Try chaining tools together

4. **Day 4**: Boss's Orders Agent
   - Learn task decomposition
   - Understand workflow management
   - Plan complex goals

5. **Day 5**: RAG Agent
   - Learn document retrieval
   - Build knowledge bases
   - Answer questions with sources

## Common Issues

### "ANTHROPIC_API_KEY not found"
```bash
# Check your .env file has the key
cat .env

# It should look like:
ANTHROPIC_API_KEY=sk-ant-abc123...
```

### "Module not found"
```bash
# Make sure you ran uv sync
uv sync

# Then run with uv
uv run src/simple_bot.py
```

### "Rate limit exceeded"
- You've used too many API calls
- Wait a minute and try again
- Or use a cheaper model in .env

### "No module named 'shared'"
- Make sure you're running from the project directory
- The Python path should include the parent directory

## Tips for Success

1. **Start Simple**: Begin with Simple Bot, then progress
2. **Read the Docs**: Each project README has good info
3. **Modify Code**: Don't just run—edit and experiment
4. **Check Notes**: Read `/notes/` for deeper learning
5. **Run Tests**: Use `pytest` to verify your changes
6. **Use Debugger**: Add `print()` statements to understand flow

## Next Steps After Quickstart

1. Read the full [README.md](README.md)
2. Check the learning notes in `/notes/`
3. Run all the demo projects
4. Modify code to experiment
5. Build your own agent!

## Get Help

- Read project READMEs
- Check `/notes/` for tutorials
- Look at test files for examples
- Review code comments
- Read [Anthropic API Docs](https://docs.anthropic.com/)

## Code Structure

Every project follows this structure:
```
project/
├── README.md          # Project-specific guide
├── .env.example       # Template for environment variables
├── pyproject.toml     # Project configuration
├── src/               # Source code
│   ├── __init__.py
│   └── agent.py       # Main agent code
└── tests/             # Unit tests
    ├── __init__.py
    └── test_agent.py
```

## Shared Utilities

All projects use utilities from `/shared/`:
- `llm_client.py` - API wrapper
- `config.py` - Configuration loading
- `utils.py` - Helper functions

These are reusable across all projects!

## Development Workflow

```bash
# 1. Enter project directory
cd 01-simple-bot

# 2. Make sure dependencies are installed
uv sync

# 3. Edit code
# ... modify src/simple_bot.py ...

# 4. Run the project
uv run src/simple_bot.py

# 5. Run tests
uv run pytest tests/

# 6. If tests fail, check the error and fix code
# ... repeat steps 3-5 ...
```

## Happy Learning!

You now have a complete workspace for learning AI agent development. Start with Simple Bot and progress through the projects. Don't worry about understanding everything immediately—these concepts build on each other.

**Good luck! 🚀**
