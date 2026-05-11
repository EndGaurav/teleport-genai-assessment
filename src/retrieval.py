from typing import List, Tuple
from .storage import LocalVectorStore, DocumentChunk
from .embedding import EmbeddingEngine

class RetrievalSystem:
    def __init__(self, vector_store: LocalVectorStore, embedding_engine: EmbeddingEngine):
        self.vector_store = vector_store
        self.embedding_engine = embedding_engine

    def strategy_a_direct(self, query: str, top_k: int = 3) -> List[Tuple[DocumentChunk, float]]:
        """Strategy A: Direct embedding search."""
        query_emb = self.embedding_engine.get_query_embedding(query)
        return self.vector_store.search(query_emb, top_k=top_k)

    def strategy_b_query_expansion(self, query: str, top_k: int = 3) -> List[Tuple[DocumentChunk, float]]:
        """Strategy B: Query Expansion before search."""
        expanded_query = self._expand_query(query)
        query_emb = self.embedding_engine.get_query_embedding(expanded_query)
        return self.vector_store.search(query_emb, top_k=top_k)

    def _expand_query(self, query: str) -> str:
        """
        Simulates query expansion. 
        In a real scenario, this would call an LLM (e.g., Gemini) to rewrite the query.
        Example: "How does the system handle peak load?" -> 
        "System performance during high traffic, scalability, load balancing, and peak usage handling."
        """
        # Hardcoded expansions for specific demo queries to show "Strategy B" logic
        expansions = {
            "How does the system handle peak load?": 
                "System performance during high traffic, scalability, load balancing, and peak usage handling.",
            "What are the security protocols?": 
                "Data encryption, authentication mechanisms, authorization, and network security measures.",
            "Tell me about the ingestion pipeline.": 
                "Data processing, chunking strategies, embedding generation, and vector database storage workflows."
        }
        
        return expansions.get(query, f"{query} (expanded context: related concepts and synonyms)")

    def benchmark_queries(self, queries: List[str]) -> dict:
        results = {}
        for q in queries:
            results[q] = {
                "strategy_a": self.strategy_a_direct(q),
                "strategy_b": self.strategy_b_query_expansion(q)
            }
        return results
