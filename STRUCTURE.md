# Complete Project Structure

Here's the full folder tree and explanation of every directory and file.

## Full Directory Tree

```
ai-agents-learning/
│
├── 📄 README.md                          Main project documentation
├── 📄 QUICKSTART.md                      5-minute quick start guide
├── 📄 STRUCTURE.md                       This file - folder structure explanation
├── 📄 pyproject.toml                     Workspace configuration
├── 📄 .gitignore                         Git ignore rules
│
├── 📁 shared/                            Reusable utilities for all projects
│   ├── __init__.py                       Package initialization
│   ├── llm_client.py                     Anthropic API wrapper class
│   ├── config.py                         Configuration and env var loading
│   └── utils.py                          Helper functions (formatting, parsing)
│
├── 📁 notes/                             Learning documentation
│   ├── 01_ai_agents_basics.md            Fundamentals of AI agents
│   ├── 02_simple_bot.md                  Simple Bot tutorial
│   ├── 03_chatbot.md                     Chatbot concepts
│   ├── 04_react_agents.md                ReAct (Reasoning + Acting) guide
│   ├── 05_boss_orders_agent.md           Task planning and execution
│   └── 06_rag_agents.md                  Retrieval-Augmented Generation
│
├── 📁 01-simple-bot/                     Project 1: Simple one-shot response
│   ├── README.md                         Project overview and exercises
│   ├── .env.example                      Environment variables template
│   ├── pyproject.toml                    Project dependencies
│   ├── src/
│   │   ├── __init__.py
│   │   └── simple_bot.py                 Main agent (single LLM call)
│   └── tests/
│       ├── __init__.py
│       └── test_simple_bot.py            Unit tests
│
├── 📁 02-chatbot/                        Project 2: Multi-turn chat
│   ├── README.md                         Project overview and exercises
│   ├── .env.example                      Environment variables template
│   ├── pyproject.toml                    Project dependencies
│   ├── src/
│   │   ├── __init__.py
│   │   └── chatbot.py                    Multi-turn chatbot with memory
│   └── tests/
│       ├── __init__.py
│       └── test_chatbot.py               Unit tests
│
├── 📁 03-react-agent/                    Project 3: Reasoning + Acting
│   ├── README.md                         Project overview and exercises
│   ├── .env.example                      Environment variables template
│   ├── pyproject.toml                    Project dependencies
│   ├── src/
│   │   ├── __init__.py
│   │   ├── tools.py                      Tool definitions and execution
│   │   └── agent.py                      ReAct agent with tool use loop
│   └── tests/
│       ├── __init__.py
│       └── test_agent.py                 Unit tests
│
├── 📁 04-boss-orders-agent/              Project 4: Task planning & execution
│   ├── README.md                         Project overview and exercises
│   ├── .env.example                      Environment variables template
│   ├── pyproject.toml                    Project dependencies
│   ├── src/
│   │   ├── __init__.py
│   │   ├── planner.py                    Goal decomposition into tasks
│   │   ├── executor.py                   Task execution engine
│   │   └── agent.py                      Orchestration and workflow
│   └── tests/
│       ├── __init__.py
│       └── test_agent.py                 Unit tests
│
└── 📁 05-rag-agent/                      Project 5: Knowledge retrieval
    ├── README.md                         Project overview and exercises
    ├── .env.example                      Environment variables template
    ├── pyproject.toml                    Project dependencies
    ├── src/
    │   ├── __init__.py
    │   ├── document_store.py             Document storage and management
    │   ├── retriever.py                  Document retrieval engines
    │   └── agent.py                      RAG agent with retrieval
    └── tests/
        ├── __init__.py
        └── test_agent.py                 Unit tests
```

## Detailed Folder Explanations

### Root Level Files

| File | Purpose |
|------|---------|
| `README.md` | Main documentation with overview and learning path |
| `QUICKSTART.md` | 5-minute getting started guide |
| `STRUCTURE.md` | This file - explains folder structure |
| `pyproject.toml` | Workspace-level Python config (dependencies, tools) |
| `.gitignore` | Files to ignore in version control |

### `/shared` - Reusable Utilities

Shared code used by all 5 projects.

| File | Purpose | Key Classes/Functions |
|------|---------|----------------------|
| `__init__.py` | Makes directory a package | Exports main utilities |
| `llm_client.py` | Anthropic API wrapper | `LLMClient` class |
| `config.py` | Environment configuration | `load_config()`, `get_api_key()` |
| `utils.py` | Helper functions | `format_context()`, `parse_json_response()` |

**Why shared?** These utilities are used identically in all projects, so centralizing them reduces duplication and makes updates easier.

### `/notes` - Learning Documentation

Educational materials for each agent type.

| File | What You'll Learn |
|------|------------------|
| `01_ai_agents_basics.md` | What are agents? How LLMs work? Basic concepts |
| `02_simple_bot.md` | Basic API calls, prompting, system prompts |
| `03_chatbot.md` | Conversation history, multi-turn chats |
| `04_react_agents.md` | Tool definitions, tool calling, reasoning loops |
| `05_boss_orders_agent.md` | Task decomposition, workflow orchestration |
| `06_rag_agents.md` | Document retrieval, prompt augmentation |

**How to use:** Read the relevant note BEFORE starting the corresponding project.

### `/01-simple-bot` - Simple Bot Project

Your first agent. Single prompt → single response.

| File | Purpose |
|------|---------|
| `README.md` | Project guide, exercises, tips |
| `.env.example` | Template for environment variables |
| `pyproject.toml` | Project-specific dependencies |
| `src/simple_bot.py` | Main agent code (~60 lines) |
| `tests/test_simple_bot.py` | Unit tests |

**Learning outcome:** Understand how to call an LLM, get responses, use system prompts.

### `/02-chatbot` - Chatbot Project

Multi-turn conversations with memory.

| File | Purpose |
|------|---------|
| `README.md` | Project guide, conversation patterns |
| `.env.example` | Template for environment variables |
| `pyproject.toml` | Project-specific dependencies |
| `src/chatbot.py` | `Chatbot` class with conversation memory |
| `tests/test_chatbot.py` | Tests for multi-turn logic |

**Learning outcome:** Understand conversation history, context management, how LLMs remember.

### `/03-react-agent` - ReAct Agent Project

Tool use with reasoning loops.

| File | Purpose |
|------|---------|
| `README.md` | Project guide, tool definitions |
| `.env.example` | Template for environment variables |
| `pyproject.toml` | Project-specific dependencies |
| `src/tools.py` | Tool definitions and execution logic |
| `src/agent.py` | ReAct loop implementation |
| `tests/test_agent.py` | Tests for tool use |

**Learning outcome:** Understand tool calling, how agents reason about which tools to use, feedback loops.

### `/04-boss-orders-agent` - Boss's Orders Agent Project

Task planning and execution workflows.

| File | Purpose |
|------|---------|
| `README.md` | Project guide, workflow patterns |
| `.env.example` | Template for environment variables |
| `pyproject.toml` | Project-specific dependencies |
| `src/planner.py` | `TaskPlanner` - decomposes goals into tasks |
| `src/executor.py` | `TaskExecutor` - executes individual tasks |
| `src/agent.py` | `BossOrdersAgent` - orchestrates workflow |
| `tests/test_agent.py` | Tests for planning and execution |

**Learning outcome:** Understand goal decomposition, task orchestration, managing complex workflows.

### `/05-rag-agent` - RAG Agent Project

Retrieval-Augmented Generation for knowledge-based QA.

| File | Purpose |
|------|---------|
| `README.md` | Project guide, retrieval patterns |
| `.env.example` | Template for environment variables |
| `pyproject.toml` | Project-specific dependencies |
| `src/document_store.py` | `Document` and `DocumentStore` classes |
| `src/retriever.py` | `Retriever` - finds relevant documents |
| `src/agent.py` | `RAGAgent` - retrieves and augments |
| `tests/test_agent.py` | Tests for retrieval and QA |

**Learning outcome:** Understand document retrieval, how to augment prompts with context, building knowledge bases.

## File Conventions

### `__init__.py` Files

Each package has one:
- Makes Python treat the directory as a package
- Usually imports key classes for easier importing

Example:
```python
# 01-simple-bot/src/__init__.py
"""Simple Bot - Starter Agent Project"""
__version__ = "0.1.0"
```

### `.env.example` Files

Template showing what environment variables are needed:
```
ANTHROPIC_API_KEY=sk-ant-your-api-key-here
MODEL=claude-3-5-sonnet-20241022
DEBUG=false
```

**Important:** Copy to `.env` (which is in `.gitignore` so your secrets don't leak)

### `pyproject.toml` Files

Project configuration:
- Package name and version
- Dependencies (anthropic, python-dotenv)
- Tool configuration (pytest, black, ruff)

### Test Files

Named `test_*.py` so pytest can find them automatically.

Typical structure:
```python
class TestSomething:
    def test_something_works(self):
        # arrange
        obj = SomeClass()
        
        # act
        result = obj.do_something()
        
        # assert
        assert result is not None
```

## Dependencies

### Project-Level (Each Project)

```toml
dependencies = [
    "anthropic>=0.25.0",  # Anthropic SDK
    "python-dotenv>=1.0.0",  # Load .env files
]
```

### Workspace-Level (Main `pyproject.toml`)

```toml
dependencies = [
    "anthropic>=0.25.0",
    "python-dotenv>=1.0.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.4.0",
    "pytest-asyncio>=0.21.0",
    "black>=23.0.0",
    "ruff>=0.1.0",
]
```

## Import Paths

### From a project importing shared utilities:

```python
import sys
from pathlib import Path

# Add parent to path so we can import shared
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from shared.llm_client import LLMClient
```

This works because:
- `__file__` = `01-simple-bot/src/simple_bot.py`
- `.parent` = `01-simple-bot/src/`
- `.parent.parent` = `01-simple-bot/`
- `.parent.parent.parent` = `ai-agents-learning/` ← where `/shared/` is

## Best Practices Reflected in Structure

1. **DRY (Don't Repeat Yourself)** - Shared utilities in `/shared/`
2. **Separation of Concerns** - Each project focuses on one concept
3. **Documentation** - Notes explain concepts before code
4. **Testability** - Every project has tests
5. **Scalability** - Each project runs independently
6. **Configuration** - Environment variables in `.env`
7. **Version Control** - `.gitignore` protects secrets

## Growth Path

```
Beginner
    ↓
01-simple-bot (5 min)
    ↓
02-chatbot (10 min)
    ↓
Intermediate
    ↓
03-react-agent (15 min)
    ↓
04-boss-orders-agent (20 min)
    ↓
Advanced
    ↓
05-rag-agent (20 min)
    ↓
Expert
    (Build your own agent!)
```

## Quick Reference

```bash
# Setup a project
cd <project-name>
cp .env.example .env
# Edit .env with your API key
uv sync
uv run src/agent.py

# Run tests
uv run pytest tests/

# View project docs
cat README.md

# View learning materials
cat ../notes/0X_<topic>.md
```

## Summary

This structure provides:
- ✅ Progressive complexity (Simple → Complex)
- ✅ Reusable utilities (DRY principle)
- ✅ Clear documentation (notes + READMEs)
- ✅ Independent projects (learn one at a time)
- ✅ Complete examples (runnable code)
- ✅ Testing (verify your learning)
- ✅ Best practices (professional structure)

Now you have everything you need to learn AI agent development! 🚀
