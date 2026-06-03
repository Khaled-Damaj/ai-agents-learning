# RAG Agent: Retrieval-Augmented Generation

## Overview

RAG combines document retrieval with generation. The agent finds relevant documents, then uses them to answer questions accurately.

## Learning Goals

- [ ] Understand document storage
- [ ] Implement retrieval
- [ ] Augment prompts with context
- [ ] Build a knowledge base
- [ ] Handle large document sets

## What You'll Build

An agent that:
1. Stores documents
2. Searches for relevant docs
3. Uses them in prompts
4. Answers based on knowledge base
5. Handles follow-up questions

## Why RAG?

**Without RAG:**
- Claude uses training data (outdated)
- Can't know about your documents
- Might make things up

**With RAG:**
- Searches YOUR documents
- Answers based on facts
- Can cite sources
- Always up-to-date

## Key Concepts

### The RAG Pipeline

```
1. Store Documents
   ↓
2. User Asks Question
   ↓
3. Search for Relevant Docs (Retrieval)
   ↓
4. Add Docs to Prompt (Augmentation)
   ↓
5. LLM Answers Using Docs (Generation)
   ↓
6. Return Answer + Sources
```

### Document Storage

```python
documents = [
    {
        "id": "doc_1",
        "title": "Python Basics",
        "content": "Python is a programming language..."
    },
    {
        "id": "doc_2", 
        "title": "Python Advanced",
        "content": "Decorators allow you to..."
    }
]
```

### Simple Retrieval

```python
def retrieve(query: str, documents: list, top_k: int = 3):
    """Find most relevant documents."""
    # For now: simple keyword matching
    # Advanced: use embeddings
    
    results = []
    for doc in documents:
        # Count matching keywords
        score = sum(1 for word in query.split() 
                   if word.lower() in doc["content"].lower())
        results.append((doc, score))
    
    return sorted(results, key=lambda x: x[1], reverse=True)[:top_k]
```

### Augmented Prompt

```python
def answer_with_rag(query: str, documents: list):
    retrieved = retrieve(query, documents)
    
    # Build context from retrieved docs
    context = "\n\n".join([
        f"Source: {doc['title']}\n{doc['content']}" 
        for doc, score in retrieved
    ])
    
    # Add to prompt
    prompt = f"""
Answer this question using the provided documents.
If information isn't in documents, say so.

Documents:
{context}

Question: {query}
"""
    
    return ask_claude(prompt)
```

## Exercises

1. **Simple Document Store**
   - Store a few documents
   - Retrieve by keyword

2. **Question Answering**
   - Ask questions about documents
   - Get answers with sources

3. **Multi-Document Synthesis**
   - Combine info from multiple docs
   - Create comprehensive answer

4. **Citation Manager**
   - Track which documents were used
   - Show sources to user

## Retrieval Methods

### Keyword Matching (Simple)
```python
score = len([w for w in query.split() 
             if w in document["content"]])
```
Fast, works for obvious keywords.

### Semantic Search (Advanced)
- Uses embeddings to find similar meaning
- More expensive but much better
- Requires embedding model

### Hybrid Search
- Combines keyword + semantic
- Best results
- Most complex

## Examples

### Legal Document Review
```
Documents: Laws, regulations, case studies
Query: "Can we do X under new law?"
Answer: "Yes/No, because... (cite law)"
```

### Medical Q&A
```
Documents: Medical papers, guidelines
Query: "What's the treatment for condition X?"
Answer: "According to guidelines... (source)"
```

### Knowledge Base
```
Documents: Company docs, policies, FAQs
Query: "How do we handle refunds?"
Answer: "According to policy... (document)"
```

## Implementation Steps

1. **Load Documents**
   - Read from files
   - Parse content
   - Store with metadata

2. **Build Retriever**
   - Simple keyword search first
   - Test quality
   - Upgrade as needed

3. **Integrate with LLM**
   - Retrieve on query
   - Add to system prompt
   - Ask Claude to answer

4. **Add Citations**
   - Track source docs
   - Show in response
   - Build confidence

5. **Test and Iterate**
   - Ask test questions
   - Check answers
   - Improve retrieval

## Challenges

**Poor Retrieval**
- Question doesn't match documents well
- Solution: Better retrieval algorithm
- Or: Better document structure

**Long Documents**
- Too much context for prompt
- Solution: Chunk documents
- Or: Extract relevant sections

**Hallucination**
- LLM makes up info not in docs
- Solution: Force "cite sources"
- Or: System prompt about being factual

**Performance**
- Searching many documents is slow
- Solution: Index documents
- Or: Use vector database

## Advanced Ideas

- **Chunking**: Split documents into sections
- **Embeddings**: Vector representations of text
- **Vector DB**: Fast similarity search
- **Reranking**: Second-pass to improve results
- **Query Expansion**: Ask better retrieval queries
- **Multi-hop**: Chain multiple retrievals

## Tools & Libraries

- **Simple**: In-memory dict + keyword search
- **Better**: Full-text search (Elasticsearch)
- **Best**: Vector DB (Pinecone, Weaviate, Milvus)
