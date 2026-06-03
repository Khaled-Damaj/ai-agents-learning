"""Document retrieval engine."""

from src.document_store import Document


class Retriever:
    """Retrieves relevant documents based on queries."""

    def __init__(self, method: str = "keyword"):
        """Initialize retriever.

        Args:
            method: Retrieval method ('keyword' for now)
        """
        self.method = method

    def retrieve(
        self,
        query: str,
        documents: list[Document],
        top_k: int = 3,
    ) -> list[tuple[Document, float]]:
        """Retrieve relevant documents for a query.

        Args:
            query: Search query
            documents: List of documents to search
            top_k: Number of top results to return

        Returns:
            List of (document, score) tuples
        """
        if self.method == "keyword":
            return self._keyword_retrieve(query, documents, top_k)
        else:
            return self._keyword_retrieve(query, documents, top_k)

    def _keyword_retrieve(
        self,
        query: str,
        documents: list[Document],
        top_k: int,
    ) -> list[tuple[Document, float]]:
        """Retrieve using keyword matching.

        Args:
            query: Search query
            documents: List of documents
            top_k: Number of results

        Returns:
            List of (document, score) tuples sorted by relevance
        """
        query_words = set(query.lower().split())
        results = []

        for doc in documents:
            score = self._calculate_keyword_score(query_words, doc.content)
            results.append((doc, score))

        results.sort(key=lambda x: x[1], reverse=True)

        return results[:top_k]

    def _calculate_keyword_score(self, query_words: set, content: str) -> float:
        """Calculate relevance score based on keyword matching.

        Args:
            query_words: Set of query words
            content: Document content

        Returns:
            Relevance score (0-1)
        """
        if not query_words:
            return 0

        content_lower = content.lower()
        matches = sum(1 for word in query_words if word in content_lower)

        return matches / len(query_words)

    def rerank(
        self,
        query: str,
        documents: list[tuple[Document, float]],
        top_k: int = 3,
    ) -> list[tuple[Document, float]]:
        """Re-rank documents for better quality.

        Args:
            query: Original query
            documents: Documents with scores
            top_k: Number of top results

        Returns:
            Re-ranked list
        """
        return documents[:top_k]


class BM25Retriever(Retriever):
    """BM25 based retriever (more sophisticated than keyword matching)."""

    def __init__(self):
        """Initialize BM25 retriever."""
        super().__init__(method="bm25")
        self.documents = []
        self.idf = {}

    def build_index(self, documents: list[Document]):
        """Build BM25 index.

        Args:
            documents: Documents to index
        """
        self.documents = documents
        self._calculate_idf(documents)

    def _calculate_idf(self, documents: list[Document]):
        """Calculate Inverse Document Frequency.

        Args:
            documents: Documents to process
        """
        word_doc_count = {}

        for doc in documents:
            words = set(doc.content.lower().split())
            for word in words:
                word_doc_count[word] = word_doc_count.get(word, 0) + 1

        num_docs = len(documents)
        for word, count in word_doc_count.items():
            self.idf[word] = (num_docs - count + 0.5) / (count + 0.5)

    def _bm25_score(self, query_words: set, content: str) -> float:
        """Calculate BM25 score.

        Args:
            query_words: Set of query words
            content: Document content

        Returns:
            BM25 score
        """
        words = content.lower().split()
        score = 0

        for word in query_words:
            if word in words:
                idf = self.idf.get(word, 0)
                tf = words.count(word) / len(words)
                score += idf * tf

        return score

    def retrieve(
        self,
        query: str,
        documents: list[Document],
        top_k: int = 3,
    ) -> list[tuple[Document, float]]:
        """Retrieve using BM25.

        Args:
            query: Search query
            documents: List of documents
            top_k: Number of results

        Returns:
            List of (document, score) tuples
        """
        self.build_index(documents)

        query_words = set(query.lower().split())
        results = []

        for doc in documents:
            score = self._bm25_score(query_words, doc.content)
            results.append((doc, score))

        results.sort(key=lambda x: x[1], reverse=True)

        return results[:top_k]
