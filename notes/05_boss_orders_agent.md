# Boss's Orders Agent: Task Planning & Execution

## Overview

An advanced agent that breaks complex goals into tasks, plans execution, and manages multiple subtasks.

## Learning Goals

- [ ] Implement task planning
- [ ] Decompose complex goals
- [ ] Manage task dependencies
- [ ] Execute multi-step workflows
- [ ] Track task status

## What You'll Build

An agent that:
1. Receives a goal ("Build a website")
2. Plans subtasks (design, code, test, deploy)
3. Executes tasks in order
4. Handles dependencies
5. Reports progress

## Key Concepts

### Task Planning

**Step 1: Receive Goal**
```
User: "I need a blog about Python"
```

**Step 2: Plan Subtasks**
```
Agent thinks:
- Task 1: Design the layout
- Task 2: Create HTML structure
- Task 3: Add CSS styling
- Task 4: Write Python content
- Task 5: Deploy site
```

**Step 3: Execute in Order**
```
✓ Design
✓ Create HTML
✓ Style
→ Write content
  Deploy
```

### Agent Roles

**Planner**: Breaks down goals
```python
planning_prompt = """
Break down this goal into specific tasks:
Goal: {goal}

Provide tasks as a list with:
1. Task name
2. Description
3. Dependencies (tasks it needs)
"""
```

**Executor**: Carries out tasks
```python
execution_prompt = """
Execute this task:
Task: {task_name}
Description: {task_desc}

Provide the result.
"""
```

**Manager**: Oversees progress
```python
management_logic = """
- Check prerequisites met
- Execute task
- Verify completion
- Move to next task
"""
```

### Workflow Structure

```python
class TaskAgent:
    def plan(self, goal: str) -> list[Task]:
        # Use LLM to break down goal
        pass
    
    def execute(self, task: Task) -> Result:
        # Use LLM to execute task
        pass
    
    def verify(self, task: Task, result: Result) -> bool:
        # Check if task completed
        pass
    
    def run(self, goal: str) -> Summary:
        # Orchestrate the whole workflow
        tasks = self.plan(goal)
        results = []
        for task in tasks:
            result = self.execute(task)
            results.append(result)
        return Summary(results)
```

## Exercises

1. **Simple Planner**
   - Break down a simple goal
   - List the tasks

2. **Sequential Executor**
   - Execute tasks one by one
   - Track results

3. **Dependency Handler**
   - Some tasks depend on others
   - Execute in right order

4. **Progress Reporter**
   - Show which tasks done
   - What's in progress
   - What's remaining

## Design Patterns

### Linear Workflow
```
Task 1 → Task 2 → Task 3 → Task 4
```
Simple, each task waits for previous.

### Parallel Workflow
```
Task 1 → Task 2a ⟿
         Task 2b ⟲ → Task 3
         Task 2c ⟿
```
Some tasks can run simultaneously.

### Conditional Workflow
```
Task 1 → Decision → Task 2a (if yes)
                 → Task 2b (if no)
         → Task 3
```
Path depends on results.

## Implementation Tips

1. **Plan First**
   - Ask LLM to break down goal
   - Parse response into tasks

2. **Execute Simply**
   - One task at a time (start)
   - Use LLM to complete task

3. **Track Progress**
   - Keep list of completed tasks
   - Show status to user

4. **Handle Errors**
   - What if task fails?
   - Should you skip or retry?
   - What about dependent tasks?

5. **Report Results**
   - What was accomplished?
   - What failed?
   - What took longest?

## Example: Recipe Creator

```
Goal: Make a chocolate cake

Plan:
1. List ingredients
2. Create step-by-step instructions
3. Add baking time info
4. Format as recipe

Execute each step, build final recipe.
```

## Challenges

**Task Estimation**
- How long will tasks take?
- How many subtasks needed?

**Error Recovery**
- What if task fails?
- Retry or skip?

**Optimization**
- Can tasks run in parallel?
- Can we skip unnecessary tasks?

## Resources

- Tool use (ReAct) - previous module
- Prompt engineering - basics module
- Python task scheduling libraries
