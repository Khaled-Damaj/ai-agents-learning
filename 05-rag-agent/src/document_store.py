"""Document storage and management."""

import uuid
from typing import Optional


class Document:
    """Represents a document in the store."""

    def __init__(
        self,
        title: str,
        content: str,
        source: str = "unknown",
        doc_id: Optional[str] = None,
    ):
        """Initialize a document.

        Args:
            title: Document title
            content: Document content/text
            source: Where document came from
            doc_id: Document ID (generated if not provided)
        """
        self.id = doc_id or str(uuid.uuid4())[:8]
        self.title = title
        self.content = content
        self.source = source

    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            "id": self.id,
            "title": self.title,
            "content": self.content,
            "source": self.source,
        }

    def __repr__(self):
        """String representation."""
        return f"Document({self.title}, {len(self.content)} chars)"


class DocumentStore:
    """Stores and manages documents."""

    def __init__(self):
        """Initialize the document store."""
        self.documents = []

    def add(self, document: Document) -> str:
        """Add a document to the store.

        Args:
            document: Document to add

        Returns:
            Document ID
        """
        self.documents.append(document)
        return document.id

    def add_dict(self, doc_dict: dict) -> str:
        """Add a document from a dictionary.

        Args:
            doc_dict: Dictionary with title, content, and optional source

        Returns:
            Document ID
        """
        doc = Document(
            title=doc_dict.get("title", "Untitled"),
            content=doc_dict.get("content", ""),
            source=doc_dict.get("source", "unknown"),
        )
        return self.add(doc)

    def get(self, doc_id: str) -> Optional[Document]:
        """Get a document by ID.

        Args:
            doc_id: Document ID

        Returns:
            Document or None
        """
        for doc in self.documents:
            if doc.id == doc_id:
                return doc
        return None

    def list(self) -> list[Document]:
        """List all documents.

        Returns:
            List of documents
        """
        return self.documents.copy()

    def remove(self, doc_id: str) -> bool:
        """Remove a document by ID.

        Args:
            doc_id: Document ID

        Returns:
            True if removed, False if not found
        """
        for i, doc in enumerate(self.documents):
            if doc.id == doc_id:
                del self.documents[i]
                return True
        return False

    def search_by_title(self, title: str) -> list[Document]:
        """Search documents by title (simple substring match).

        Args:
            title: Title substring to search for

        Returns:
            List of matching documents
        """
        return [doc for doc in self.documents if title.lower() in doc.title.lower()]

    def __len__(self):
        """Get number of documents."""
        return len(self.documents)

    def __repr__(self):
        """String representation."""
        return f"DocumentStore({len(self.documents)} documents)"
