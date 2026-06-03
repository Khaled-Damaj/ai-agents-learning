# Boss's Orders Agent: Task Planning & Execution

Build complex workflows by breaking goals into tasks and executing them step by step.

## Learning Objectives

- Implement task decomposition
- Create execution plans
- Manage task dependencies
- Build multi-step workflows
- Track progress

## Project Structure

```
04-boss-orders-agent/
├── README.md
├── .env.example
├── pyproject.toml
├── src/
│   ├── __init__.py
│   ├── planner.py      # Break goals into tasks
│   ├── executor.py     # Execute individual tasks
│   └── agent.py        # Orchestrate workflow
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
1. Receives a goal ("Write a blog post about Python")
2. Plans subtasks (outline, write intro, write body, write conclusion, proofread)
3. Executes each task in order
4. Reports progress
5. Returns complete result

## Workflow Pattern

```
Goal Input
    ↓
[Planner] → Break into tasks
    ↓
[Executor] → Execute task 1
    ↓
[Executor] → Execute task 2
    ↓
(repeat for all tasks)
    ↓
Combine Results
    ↓
Output
```

## Key Concepts

### Task Decomposition

Ask Claude to break down a goal:
```python
planning_prompt = f"""
Break down this goal into specific, actionable tasks:

Goal: {goal}

For each task, provide:
1. Task name
2. Description
3. Prerequisites (what must be done first)

Format as a numbered list.
"""
```

### Task Execution

Execute each task separately:
```python
execution_prompt = f"""
Complete this task:

Task: {task_name}
Description: {task_description}

Provide the output/result of this task.
"""
```

### Workflow Management

Track which tasks are done:
```python
completed_tasks = []
for task in tasks:
    result = execute_task(task)
    completed_tasks.append({
        "task": task,
        "result": result,
        "status": "completed"
    })
```

## Exercises

### 1. Simple Goal Breakdown
- Goal: "Create a recipe"
- Tasks: outline ingredients, write steps

### 2. Sequential Execution
- Execute tasks one by one
- Combine results

### 3. Dependent Tasks
- Some tasks depend on others
- Execute in correct order

### 4. Progress Reporting
- Show which tasks done
- Show current task
- Show estimated time remaining

## Code Pattern

```python
class TaskAgent:
    def plan(self, goal: str) -> list[Task]:
        prompt = f"Break down this goal into tasks: {goal}"
        response = self.client.complete(prompt)
        return parse_tasks(response)
    
    def execute(self, task: Task) -> str:
        prompt = f"Execute: {task.description}"
        return self.client.complete(prompt)
    
    def run(self, goal: str) -> dict:
        tasks = self.plan(goal)
        results = []
        for task in tasks:
            result = self.execute(task)
            results.append(result)
        return {
            "goal": goal,
            "tasks": tasks,
            "results": results
        }
```

## Examples

### Blog Post Writer
```
Goal: Write a blog post about Python
Tasks:
1. Create outline
2. Write introduction
3. Write main content
4. Write conclusion
5. Proofread and edit
```

### Website Planner
```
Goal: Plan a website
Tasks:
1. Define features
2. Create sitemap
3. Design layout
4. Plan database
5. List technologies
```

### Report Generator
```
Goal: Generate sales report
Tasks:
1. Gather data
2. Analyze trends
3. Create visualizations
4. Write summary
5. Format for presentation
```

## Tips

- Keep tasks focused (one thing each)
- Make prerequisites clear
- Execute in dependency order
- Save intermediate results
- Show progress to user

## Common Issues

| Problem | Solution |
|---------|----------|
| "Tasks are too big" | Ask Claude for more granular breakdown |
| "Tasks are circular" | Check dependencies, visualize as graph |
| "Slow execution" | Consider parallel execution |
| "Quality varies" | Use system prompt to guide behavior |

## Debugging

Add logging to track execution:
```python
for i, task in enumerate(tasks):
    print(f"Task {i+1}/{len(tasks)}: {task.name}")
    result = execute_task(task)
    print(f"✓ Complete")
    print(f"Result: {result[:100]}...")
```

## Advanced Ideas

- **Parallel Execution**: Run independent tasks simultaneously
- **Conditional Logic**: Branch based on results
- **Retry Logic**: Re-execute failed tasks
- **Caching**: Store results to avoid recomputation
- **Monitoring**: Track success rate of tasks

## Comparing with ReAct Agent

| Feature | ReAct | Task Agent |
|---------|-------|-----------|
| Tools | Single use each | Used across tasks |
| Duration | Seconds | Minutes |
| Complexity | Medium | High |
| Use Case | Problem solving | Project management |

## Next Steps

- Try the RAG agent for knowledge retrieval
- Combine with ReAct agent for tool-using tasks
- Read `/notes/05_boss_orders_agent.md`
- Build your own goal with planning

## Resources

- [Anthropic API Docs](https://docs.anthropic.com/)
- [Prompt Engineering Patterns](https://docs.anthropic.com/claude/docs/prompt-engineering)
