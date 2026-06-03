"""RAG Agent: Retrieval-Augmented Generation."""

import sys
from pathlib import Path

from dotenv import load_dotenv

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from shared.config import load_config
from shared.llm_client import LLMClient
from src.document_store import Document, DocumentStore
from src.retriever import Retriever


class RAGAgent:
    """Agent that answers questions using retrieved documents."""

    def __init__(self):
        """Initialize the RAG agent."""
        load_dotenv()
        config = load_config()

        self.client = LLMClient(api_key=config["api_key"], model=config["model"])
        self.store = DocumentStore()
        self.retriever = Retriever(method="keyword")

    def add_document(self, title: str, content: str, source: str = "unknown") -> str:
        """Add a document to the knowledge base.

        Args:
            title: Document title
            content: Document text
            source: Where the document came from

        Returns:
            Document ID
        """
        doc = Document(title=title, content=content, source=source)
        return self.store.add(doc)

    def answer(self, query: str, top_k: int = 3) -> dict:
        """Answer a question using the knowledge base.

        Args:
            query: Question to answer
            top_k: Number of documents to retrieve

        Returns:
            Dictionary with answer and sources
        """
        print(f"\n🔍 Query: {query}")

        retrieved = self.retriever.retrieve(query, self.store.list(), top_k=top_k)

        print(f"📚 Retrieved {len(retrieved)} documents:")
        for doc, score in retrieved:
            print(f"  - {doc.title} (relevance: {score:.2f})")

        context = "\n\n".join(
            [f"Source: {doc.title} ({doc.source})\n{doc.content}" for doc, _ in retrieved]
        )

        prompt = f"""
Based on the following documents, answer the question.
If the answer is not in the documents, say so.

Documents:
{context}

Question: {query}

Answer:
"""

        response = self.client.complete(
            prompt=prompt,
            system="You are a helpful assistant. Answer based on the provided documents. Always cite your sources.",
            max_tokens=1024,
        )

        return {
            "query": query,
            "answer": response,
            "sources": [doc.title for doc, _ in retrieved],
        }

    def interactive_qa(self):
        """Run interactive Q&A mode."""
        print("=" * 60)
        print("RAG Agent - Question Answering")
        print("=" * 60)
        print(f"Knowledge base: {len(self.store)} documents\n")

        while True:
            try:
                query = input("Your question: ").strip()
                if not query:
                    continue
                if query.lower() == "quit":
                    break

                result = self.answer(query)

                print(f"\n📝 Answer:\n{result['answer']}")
                print(f"\n📌 Sources: {', '.join(result['sources'])}\n")

            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except Exception as e:
                print(f"Error: {e}")


def main():
    """Run the RAG agent demo."""
    agent = RAGAgent()

    print("=" * 60)
    print("RAG Agent Demo - Building Knowledge Base")
    print("=" * 60)

    documents = [
        {
            "title": "Python Basics",
            "content": "Python is a high-level, interpreted programming language created by Guido van Rossum in 1991. It emphasizes code readability and simplicity. Python uses indentation for code blocks and has a simple syntax that makes it ideal for beginners.",
            "source": "Python_Guide.pdf",
        },
        {
            "title": "Python Features",
            "content": "Python features include: dynamic typing, automatic memory management, built-in data structures like lists and dictionaries, extensive standard library, support for functional and object-oriented programming, and a large community.",
            "source": "Python_Features.pdf",
        },
        {
            "title": "AI and Machine Learning",
            "content": "Artificial Intelligence (AI) is the simulation of human intelligence by machines. Machine learning is a subset of AI that enables systems to learn from data. Python has become the leading language for AI and ML with libraries like TensorFlow, PyTorch, and scikit-learn.",
            "source": "AI_ML_Guide.pdf",
        },
        {
            "title": "Web Development",
            "content": "Web development involves creating websites and web applications. Python has popular web frameworks like Django and Flask. Django is a full-featured framework with built-in admin panels, ORM, and authentication. Flask is a lightweight micro-framework for building simple web apps.",
            "source": "WebDev_Guide.pdf",
        },
    ]

    print("\nAdding documents to knowledge base...\n")
    for doc in documents:
        doc_id = agent.add_document(
            title=doc["title"],
            content=doc["content"],
            source=doc["source"],
        )
        print(f"✓ Added: {doc['title']} (ID: {doc_id})")

    print(f"\n✓ Knowledge base has {len(agent.store)} documents\n")

    print("=" * 60)
    print("Answering sample questions...")
    print("=" * 60)

    sample_questions = [
        "What is Python and who created it?",
        "What frameworks can I use for web development with Python?",
        "How is Python related to AI and machine learning?",
    ]

    for question in sample_questions:
        result = agent.answer(question, top_k=2)
        print(f"\nQuestion: {question}")
        print(f"Answer: {result['answer']}")
        print(f"Sources: {', '.join(result['sources'])}")

    print("\n" + "=" * 60)
    print("Starting interactive Q&A mode...")
    print("Type 'quit' to exit")
    print("=" * 60)

    agent.interactive_qa()


if __name__ == "__main__":
    main()
