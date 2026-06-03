"""Tests for RAG agent."""

import pytest

from src.document_store import Document, DocumentStore
from src.retriever import Retriever, BM25Retriever


class TestDocument:
    """Tests for Document class."""

    def test_document_creation(self):
        """Test document creation."""
        doc = Document(
            title="Test Doc",
            content="This is test content",
            source="test.txt",
        )
        assert doc.title == "Test Doc"
        assert doc.content == "This is test content"
        assert doc.id is not None

    def test_document_to_dict(self):
        """Test document to dict conversion."""
        doc = Document(title="Test", content="Content")
        doc_dict = doc.to_dict()
        assert doc_dict["title"] == "Test"
        assert doc_dict["id"] == doc.id


class TestDocumentStore:
    """Tests for document storage."""

    def test_store_creation(self):
        """Test store creation."""
        store = DocumentStore()
        assert len(store) == 0

    def test_add_document(self):
        """Test adding documents."""
        store = DocumentStore()
        doc = Document(title="Test", content="Content")
        doc_id = store.add(doc)

        assert len(store) == 1
        assert doc_id is not None

    def test_get_document(self):
        """Test retrieving documents."""
        store = DocumentStore()
        doc = Document(title="Test", content="Content")
        doc_id = store.add(doc)

        retrieved = store.get(doc_id)
        assert retrieved is not None
        assert retrieved.title == "Test"

    def test_list_documents(self):
        """Test listing documents."""
        store = DocumentStore()
        doc1 = Document(title="Doc1", content="Content1")
        doc2 = Document(title="Doc2", content="Content2")
        store.add(doc1)
        store.add(doc2)

        docs = store.list()
        assert len(docs) == 2

    def test_search_by_title(self):
        """Test search by title."""
        store = DocumentStore()
        doc1 = Document(title="Python Guide", content="Python content")
        doc2 = Document(title="Java Guide", content="Java content")
        store.add(doc1)
        store.add(doc2)

        results = store.search_by_title("Python")
        assert len(results) == 1
        assert results[0].title == "Python Guide"

    def test_remove_document(self):
        """Test removing documents."""
        store = DocumentStore()
        doc = Document(title="Test", content="Content")
        doc_id = store.add(doc)

        assert store.remove(doc_id)
        assert len(store) == 0


class TestRetriever:
    """Tests for document retrieval."""

    def test_retriever_creation(self):
        """Test retriever creation."""
        retriever = Retriever()
        assert retriever is not None

    def test_keyword_retrieval(self):
        """Test keyword-based retrieval."""
        retriever = Retriever(method="keyword")

        docs = [
            Document(title="Python", content="Python is a programming language"),
            Document(title="Java", content="Java is another programming language"),
            Document(title="HTML", content="HTML is for web pages"),
        ]

        results = retriever.retrieve("Python programming", docs, top_k=2)

        assert len(results) <= 2
        assert len(results) > 0
        assert results[0][0].title == "Python"

    def test_retrieval_scoring(self):
        """Test that retrieval produces scores."""
        retriever = Retriever()

        docs = [
            Document(title="A", content="python python python"),
            Document(title="B", content="python java"),
            Document(title="C", content="java ruby"),
        ]

        results = retriever.retrieve("python", docs, top_k=3)

        assert all(isinstance(score, float) for _, score in results)
        assert results[0][1] >= results[1][1] >= results[2][1]


class TestBM25Retriever:
    """Tests for BM25 retriever."""

    def test_bm25_creation(self):
        """Test BM25 retriever creation."""
        retriever = BM25Retriever()
        assert retriever is not None

    def test_bm25_retrieval(self):
        """Test BM25 retrieval."""
        retriever = BM25Retriever()

        docs = [
            Document(title="Python", content="Python is a great programming language"),
            Document(title="Java", content="Java is powerful"),
            Document(title="Rust", content="Rust is safe"),
        ]

        results = retriever.retrieve("programming language", docs, top_k=2)

        assert len(results) <= 2
        assert len(results) > 0


class TestRAGAgent:
    """Tests for RAG agent."""

    def test_agent_initialization(self):
        """Test agent initialization."""
        from src.agent import RAGAgent

        agent = RAGAgent()
        assert agent.client is not None
        assert agent.store is not None
        assert agent.retriever is not None

    def test_add_document(self):
        """Test adding documents."""
        from src.agent import RAGAgent

        agent = RAGAgent()
        doc_id = agent.add_document(
            title="Test",
            content="Test content",
        )

        assert doc_id is not None
        assert len(agent.store) == 1

    @pytest.mark.skipif(
        not __import__("os").getenv("ANTHROPIC_API_KEY"),
        reason="ANTHROPIC_API_KEY not set",
    )
    def test_answer_question(self):
        """Test answering questions."""
        from src.agent import RAGAgent

        agent = RAGAgent()
        agent.add_document(
            title="Python",
            content="Python is a programming language created in 1991",
        )

        result = agent.answer("When was Python created?")

        assert result["answer"] is not None
        assert "1991" in result["answer"] or "Python" in result["answer"]
