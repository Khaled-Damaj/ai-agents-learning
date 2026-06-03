# Structured Learning Path

Follow this guide to learn AI agent development systematically.

## ⏱️ Total Time Commitment

- **Week 1**: Basics (20-30 minutes per day)
- **Week 2**: Intermediate (30-40 minutes per day)
- **Week 3**: Advanced (40-60 minutes per day)
- **Total**: ~5-7 hours spread over 3 weeks

## 📚 How to Use This Workspace

### Daily Structure

1. **Read** (5-10 min): Learning notes
2. **Code** (10-15 min): Run project demo
3. **Experiment** (10-15 min): Modify and test
4. **Understand** (5-10 min): Read project README

## 🚀 Week 1: Foundations

### Day 1: AI Agent Basics & Setup
- **Read**: `notes/01_ai_agents_basics.md`
- **Do**: Setup API key, run `01-simple-bot`
- **Experiment**: Change the prompt, ask different questions
- **Time**: 20 minutes
- **Outcome**: Understand what agents are, how to call an LLM

**Key Question**: Can you explain to someone what an AI agent is?

### Day 2: Simple Bot Deep Dive
- **Read**: `notes/02_simple_bot.md` + `01-simple-bot/README.md`
- **Do**: Run all exercises in the README
  - Hello World
  - Question Answering
  - Role Playing
  - Code Generation
- **Experiment**: Create your own personality (e.g., "You are a pirate")
- **Time**: 30 minutes
- **Outcome**: Comfortable with system prompts and basic prompting

**Key Question**: How do system prompts change Claude's behavior?

### Day 3: Chatbot Basics
- **Read**: `notes/03_chatbot.md` + `02-chatbot/README.md`
- **Do**: Run chatbot, have a conversation
  - Talk about something specific (like Python)
  - See how it remembers context
  - Type `show` to see conversation history
- **Experiment**: 
  - Give it a personality
  - Try to confuse it (can it keep track of contradictions?)
  - Reset and start fresh
- **Time**: 25 minutes
- **Outcome**: Understand conversation memory and context

**Key Question**: Why does the chatbot know what you said 5 messages ago?

### Day 4: Chatbot Deep Dive
- **Read**: Review `02-chatbot/README.md` - Memory Management section
- **Do**: 
  - Implement conversation saving (modify code)
  - Add a "reset" command if not present
  - Run tests: `uv run pytest tests/`
- **Experiment**: 
  - Save conversations to file
  - Load and continue old conversations
  - Try summarizing old messages
- **Time**: 30 minutes
- **Outcome**: Understand conversation state management

**Key Question**: What happens if conversations get very long? How would you optimize?

### Day 5: Week 1 Review
- **Do**: 
  - Run all 2 projects again
  - Write down key concepts learned
  - Create a cheat sheet for prompting
- **Experiment**: Build your own simple chatbot with a unique personality
- **Time**: 20 minutes
- **Outcome**: Consolidate Week 1 learning

## 🎯 Week 2: Building Intelligent Agents

### Day 6: ReAct Fundamentals
- **Read**: `notes/04_react_agents.md` + `03-react-agent/README.md`
- **Do**: Run ReAct agent demo
  - See it use the calculator
  - Watch the tool use loop
  - Understand tool definitions
- **Experiment**: Ask it math questions
  - "What is 50 * 3 + 25?"
  - "Convert 100 celsius to fahrenheit"
  - "Find info about Python"
- **Time**: 30 minutes
- **Outcome**: Understand how agents decide to use tools

**Key Question**: How does Claude know which tool to use and with what arguments?

### Day 7: ReAct Tool Creation
- **Read**: `03-react-agent/src/tools.py` - understand tool structure
- **Do**:
  - Modify existing tools
  - Create a new tool (e.g., "weather" simulator)
  - Add tool to available tools
- **Experiment**: 
  - Make tools that call other tools
  - Try invalid inputs to see error handling
  - Test tool descriptions matter
- **Time**: 35 minutes
- **Outcome**: Comfortable defining and implementing tools

**Key Question**: What happens if a tool description is too vague?

### Day 8: Task Planning Intro
- **Read**: `notes/05_boss_orders_agent.md` + `04-boss-orders-agent/README.md`
- **Do**: Run task planning agent
  - Watch it break down a goal
  - See task execution
  - Review the plan it created
- **Experiment**: Try different goals
  - "Write a short story"
  - "Create a recipe"
  - "Plan a trip"
- **Time**: 25 minutes
- **Outcome**: Understand goal decomposition

**Key Question**: How does the agent decide what tasks are needed?

### Day 9: Task Orchestration
- **Read**: `04-boss-orders-agent/src/planner.py` and `executor.py`
- **Do**:
  - Modify task parsing
  - Add task validation
  - Implement task dependencies
- **Experiment**:
  - Create tasks that require specific order
  - Add retry logic for failed tasks
  - Track execution time
- **Time**: 35 minutes
- **Outcome**: Understand workflow orchestration

**Key Question**: How would you parallelize independent tasks?

### Day 10: Knowledge Retrieval Intro
- **Read**: `notes/06_rag_agents.md` + `05-rag-agent/README.md`
- **Do**: Run RAG agent demo
  - See documents get added
  - Watch retrieval happen
  - See answers with sources
- **Experiment**: Add your own documents
  - "Write a guide about Python"
  - "Add tech articles"
  - Ask questions and see if it finds relevant docs
- **Time**: 25 minutes
- **Outcome**: Understand RAG fundamentals

**Key Question**: Why is retrieval important for accuracy?

## 🔬 Week 3: Advanced Techniques

### Day 11: RAG Deep Dive
- **Read**: `05-rag-agent/src/retriever.py` - understand retrieval methods
- **Do**:
  - Test keyword retrieval vs BM25
  - Build a larger knowledge base (10+ docs)
  - Measure retrieval quality
- **Experiment**:
  - Compare retrieval methods
  - Try semantic vs keyword search
  - Implement a scoring display
- **Time**: 35 minutes
- **Outcome**: Understand retrieval quality metrics

**Key Question**: How would you improve retrieval accuracy?

### Day 12: Combining Concepts
- **Read**: Review all project READMEs
- **Do**: 
  - Make chatbot + ReAct agent (chatbot that uses tools)
  - Make RAG + ReAct agent (retrieve docs, then use tools)
  - Test interactions
- **Experiment**: Combine 2 or more concepts
- **Time**: 40 minutes
- **Outcome**: Understand how concepts interact

**Key Question**: How do you decide which agent architecture to use?

### Day 13: Error Handling
- **Do**: 
  - Break each agent intentionally
  - Add error handling
  - Make agents robust
  - Run full test suite
- **Experiment**:
  - What happens with bad inputs?
  - How do agents handle API errors?
  - Can you add retry logic?
- **Time**: 30 minutes
- **Outcome**: Build production-ready agents

**Key Question**: What are the failure modes of each agent type?

### Day 14: Build Your Own Agent
- **Do**: Create a NEW agent combining multiple concepts
  - Choose your domain (e.g., cooking, travel, coding)
  - Combine 2-3 agent types
  - Make it useful
- **Experiment**: 
  - Make it work well
  - Add unique features
  - Test thoroughly
- **Time**: 60 minutes
- **Outcome**: Create something unique

**Key Project Ideas**:
- **Code Helper**: RAG (learn from docs) + ReAct (run code) 
- **Trip Planner**: Boss Orders (plan trip) + RAG (search destinations)
- **Coding Assistant**: ReAct (use tools) + Chatbot (remember context)
- **Research Bot**: RAG (find sources) + Boss Orders (write report)

### Day 15: Week 3 Review & Next Steps
- **Do**:
  - Review all 5 projects one more time
  - Run your custom agent
  - Create a summary of what you learned
- **Reflect**: 
  - What surprised you?
  - What was hardest?
  - What was most useful?
  - What would you build next?
- **Time**: 30 minutes
- **Outcome**: Mastery of AI agent concepts

## 🎓 Learning Milestones

### Week 1 - Foundations
- [ ] Understand how LLMs work in agents
- [ ] Can write effective prompts
- [ ] Understand conversation memory
- [ ] Built and modified a chatbot

### Week 2 - Building Blocks
- [ ] Understand tool calling
- [ ] Can define and implement tools
- [ ] Understand task decomposition
- [ ] Know when to use which agent type

### Week 3 - Advanced
- [ ] Built a RAG system
- [ ] Combined multiple agent concepts
- [ ] Added error handling
- [ ] Built a custom agent

## 💡 Tips for Success

### Reading Notes
- Read notes **before** running code
- Don't try to understand everything on first read
- Review notes after running code
- Take notes on key concepts

### Running Projects
- Always start with the demo
- Follow the exercises in README
- Modify code even if not asked
- Break things intentionally

### Experimenting
- Change one thing at a time
- Notice the differences
- Ask "why did that happen?"
- Try to break the agent

### Building Your Own
- Start simple
- Add features one at a time
- Test at each step
- Refactor when needed

## 🔗 Concept Dependencies

```
AI Agents Basics
    ├─ Simple Bot
    │   └─ Chatbot
    │       ├─ ReAct Agent
    │       │   └─ Boss Orders Agent
    │       └─ RAG Agent
    │           └─ Advanced Combinations
```

**Don't skip earlier projects.** Each builds on previous understanding.

## 📊 Self-Assessment

After each day, ask yourself:

1. **Can I explain it?** - To someone else in simple terms
2. **Can I code it?** - Could you write it from memory?
3. **Can I debug it?** - Know what to do if it breaks?
4. **Can I extend it?** - Could you add features?
5. **Can I apply it?** - Could you use this in a real project?

If you answer "no" to any, spend extra time on that topic.

## 🚀 After This Learning Path

Once you've completed all 15 days:

1. **Deepen Knowledge**
   - Study Anthropic documentation deeply
   - Try advanced features (vision, extended thinking)
   - Build larger projects

2. **Explore Alternatives**
   - Try other LLM APIs (OpenAI, etc.)
   - Learn other frameworks (LangChain, LlamaIndex)
   - Compare different approaches

3. **Build Real Projects**
   - Solve real problems
   - Deploy to production
   - Gather user feedback
   - Iterate

4. **Stay Current**
   - Follow AI research
   - Try new techniques
   - Join communities
   - Share what you learn

## 📖 Resources

### In This Workspace
- `/notes/` - Learning documentation
- `/shared/` - Reusable code
- Each project's `README.md` - Project-specific guides

### External
- [Anthropic Documentation](https://docs.anthropic.com/)
- [Prompt Engineering Guide](https://docs.anthropic.com/claude/docs/prompt-engineering)
- [Tool Use Guide](https://docs.anthropic.com/claude/docs/tool-use)

## ⏰ Time Budget

```
Week 1: 2-3 hours
├─ Day 1: 20 min
├─ Day 2: 30 min
├─ Day 3: 25 min
├─ Day 4: 30 min
└─ Day 5: 20 min

Week 2: 3-4 hours
├─ Day 6: 30 min
├─ Day 7: 35 min
├─ Day 8: 25 min
├─ Day 9: 35 min
└─ Day 10: 25 min

Week 3: 3-4 hours
├─ Day 11: 35 min
├─ Day 12: 40 min
├─ Day 13: 30 min
├─ Day 14: 60 min
└─ Day 15: 30 min

Total: 5-7 hours over 3 weeks
```

## 🎯 Daily Checklist

Each day:
- [ ] Read learning notes (5-10 min)
- [ ] Run project demo (5 min)
- [ ] Do experiments (10-15 min)
- [ ] Review what you learned (5 min)
- [ ] Move to next checkpoint

## Final Thoughts

This learning path is structured, but not rigid:
- Go slower if needed
- Spend extra time on hard concepts
- Skip sections you already know
- Build more projects if interested
- Come back to review later

The goal is **deep understanding**, not speed.

**Happy learning! 🚀**
