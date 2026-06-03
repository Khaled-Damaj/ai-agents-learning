# RAG Agent: Retrieval-Augmented Generation

Build knowledge-based agents that answer questions about documents.

## Learning Objectives

- Implement document storage
- Retrieve relevant documents
- Augment prompts with context
- Build knowledge-based QA systems
- Handle document search

## Project Structure

```
05-rag-agent/
├── README.md
├── .env.example
├── pyproject.toml
├── src/
│   ├── __init__.py
│   ├── document_store.py    # Store and manage documents
│   ├── retriever.py         # Retrieve relevant documents
│   └── agent.py             # RAG agent implementation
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
1. Stores documents in memory
2. User asks a question
3. Retrieves relevant documents
4. Augments prompt with document context
5. LLM answers based on documents
6. Returns answer with sources

## Why RAG?

**Without RAG:**
- LLM uses training data (old)
- No knowledge of your documents
- Might hallucinate

**With RAG:**
- Searches YOUR documents
- Answers based on facts
- Can cite sources
- Always up-to-date

## Key Concepts

### Document Storage

```python
documents = [
    {
        "id": "doc_1",
        "title": "Python Guide",
        "content": "Python is a programming language...",
        "source": "learning.pdf"
    },
]
```

### Retrieval

```python
def retrieve(query: str, documents: list, k: int = 3):
    """Find most relevant documents."""
    results = []
    for doc in documents:
        score = calculate_similarity(query, doc["content"])
        results.append((doc, score))
    
    return sorted(results, key=lambda x: x[1], reverse=True)[:k]
```

### Augmentation

```python
context = "\n\n".join([
    f"From {doc['source']}:\n{doc['content']}"
    for doc, score in retrieved
])

prompt = f"""
Answer based on these documents:
{context}

Question: {query}
"""
```

## Exercises

### 1. Simple Document Store
- Add documents
- List documents
- Retrieve by ID

### 2. Basic Retrieval
- Search documents by keyword
- Return top matches

### 3. Question Answering
- Answer questions about documents
- Show sources

### 4. Multi-Document QA
- Combine info from multiple documents
- Create comprehensive answer

## Retrieval Methods

### Keyword Matching (Simple, Fast)
```python
def keyword_score(query: str, doc: str) -> float:
    words = set(query.lower().split())
    matches = sum(1 for w in words if w in doc.lower())
    return matches / len(words)
```

Pros: Fast, works for obvious keywords
Cons: Misses synonyms, inflexible

### Semantic Search (Advanced, Better)
Uses embeddings to find similar meaning.
Requires embedding model (more complex).

### Hybrid Approach
Combines keyword + semantic for best results.

## Code Pattern

```python
class RAGAgent:
    def __init__(self):
        self.store = DocumentStore()
        self.retriever = Retriever()
    
    def add_document(self, doc: dict):
        self.store.add(doc)
    
    def answer(self, question: str) -> str:
        docs = self.retriever.retrieve(
            question, 
            self.store.documents
        )
        
        context = "\n".join([d["content"] for d in docs])
        
        prompt = f"""
Based on these documents:
{context}

Answer: {question}
"""
        return self.client.complete(prompt)
```

## Examples

### Customer Support Bot
```
Documents: Support articles, FAQs, policies
Question: "How do I reset my password?"
Answer: "According to our docs..."
```

### Medical Information
```
Documents: Medical journals, guidelines
Question: "What causes diabetes?"
Answer: "Research shows..."
```

### Company Knowledge Base
```
Documents: Policies, procedures, docs
Question: "What's the vacation policy?"
Answer: "According to policy..."
```

## Tips

- Start with keyword search
- Increase number of documents gradually
- Show document sources
- Test retrieval quality
- Monitor relevance

## Common Issues

| Problem | Solution |
|---------|----------|
| "Poor retrieval" | Try better search algorithm |
| "Slow searches" | Add indexing or caching |
| "Outdated results" | Keep documents fresh |
| "Too much context" | Limit retrieved documents |
| "Hallucination" | Add "cite sources" instruction |

## Debugging

```python
query = "What is Python?"
docs = retriever.retrieve(query)

print("Query:", query)
print("\nFound documents:")
for doc in docs:
    print(f"- {doc['title']} (score: {score})")

print("\nContext sent to LLM:")
print(context)
```

## Advanced Ideas

- **Chunking**: Split large documents
- **Embeddings**: Vector similarity search
- **Re-ranking**: Second-pass to improve results
- **Query Expansion**: Ask better retrieval questions
- **Filtering**: Category/date filters
- **Vector DB**: Pinecone, Weaviate, Milvus

## Upgrading Retrieval

### Stage 1: Keyword Search
Simple, fast, good for small documents.

### Stage 2: TF-IDF
Better than keyword search, detects importance.

### Stage 3: Embeddings
Semantic search, handles synonyms.

### Stage 4: Vector DB + Embeddings
Fast semantic search at scale.

## Next Steps

- Read `/notes/06_rag_agents.md`
- Implement embeddings (requires OpenAI or similar)
- Try with real documents
- Combine with other agents

## Resources

- [RAG Pattern](https://docs.anthropic.com/claude/docs/retrieval-augmented-generation)
- [Prompt Engineering for RAG](https://docs.anthropic.com/claude/docs/prompt-engineering)
- [Vector Databases](https://en.wikipedia.org/wiki/Vector_database)
