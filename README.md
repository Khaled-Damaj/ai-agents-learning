# AI Agents Learning Workspace

A structured, beginner-friendly workspace for learning AI agent development with Python. This workspace contains multiple independent agent projects, each teaching different concepts and techniques.

## 🎯 Project Overview

This workspace is designed to help you learn AI agent development progressively, from simple concepts to advanced architectures.

### Projects Included

1. **Simple Bot** - Get an LLM response to a prompt
2. **Chatbot** - Multi-turn conversation with context
3. **ReAct Agent** - Reasoning + Acting with tools
4. **Boss's Orders Agent** - Task planning and execution
5. **RAG Agent** - Retrieval-Augmented Generation with documents

## 📁 Folder Structure

```
ai-agents-learning/
├── shared/              # Reusable utilities and helpers
├── notes/               # Learning notes for each project
├── 01-simple-bot/       # Starter project
├── 02-chatbot/          # Multi-turn conversation
├── 03-react-agent/      # Tool use and reasoning
├── 04-boss-orders-agent/# Complex task orchestration
└── 05-rag-agent/        # Document retrieval and generation
```

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- `uv` package manager ([install here](https://docs.astral.sh/uv/))
- API key for Claude (get one at [Anthropic Console](https://console.anthropic.com/))

### Running a Project

```bash
# Navigate to a project directory
cd 01-simple-bot

# Create virtual environment (uv handles this)
uv sync

# Create .env file from .env.example
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY

# Run the project
uv run src/simple_bot.py
```

## 📚 Learning Path

1. Start with **Simple Bot** to understand basic LLM calls
2. Move to **Chatbot** to learn conversation management
3. Explore **ReAct Agent** for tool integration
4. Study **Boss's Orders Agent** for task orchestration
5. Master **RAG Agent** for knowledge-based systems

## 📖 Folder Purposes

### `/shared`
Reusable utilities for all projects:
- `llm_client.py` - Anthropic API wrapper
- `config.py` - Configuration management
- `utils.py` - Common helper functions

### `/notes`
Learning documentation for each project type. Read these before diving into code.

### `/01-simple-bot` through `/05-rag-agent`
Each project is self-contained and includes:
- `README.md` - Project-specific documentation
- `.env.example` - Environment variables template
- `pyproject.toml` - Project configuration and dependencies
- `src/` - Source code
- `tests/` - Unit tests

## 🛠️ Development Workflow

Each project follows this workflow:
1. Read the project README
2. Check the notes in `/notes` for context
3. Set up the environment (`.env` file)
4. Run the project with `uv run`
5. Write tests in the `tests/` directory
6. Explore and modify the code

## 📦 Package Management

This workspace uses `uv` for package management:
- Fast, reliable Python package installation
- Lock files for reproducibility
- Each project has its own `pyproject.toml`

## 🔑 Environment Variables

Each project needs:
- `ANTHROPIC_API_KEY` - Your Claude API key

Copy `.env.example` to `.env` and fill in your values.

## 💡 Best Practices

- Read the learning notes before coding
- Start with the simplest project first
- Modify existing code to understand how it works
- Write tests for your modifications
- Use virtual environments (`uv` manages this)
- Keep secrets in `.env` (never commit this file)

## 🤔 Next Steps

After completing all projects:
- Combine concepts to build your own agent
- Integrate with external APIs
- Add persistent storage
- Build a web interface
- Deploy as a service

Happy learning! 🚀
