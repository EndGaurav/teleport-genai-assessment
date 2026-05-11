import numpy as np
from typing import List, Tuple
from .ingestion import DocumentChunk

class LocalVectorStore:
    def __init__(self):
        self.embeddings = [] # List of np.ndarray
        self.chunks = []     # List of DocumentChunk

    def add_chunks(self, chunks: List[DocumentChunk], embeddings: np.ndarray):
        if len(chunks) != len(embeddings):
            raise ValueError("Number of chunks must match number of embeddings")
        
        self.chunks.extend(chunks)
        self.embeddings.extend(list(embeddings))

    def search(self, query_embedding: np.ndarray, top_k: int = 3) -> List[Tuple[DocumentChunk, float]]:
        if not self.embeddings:
            return []

        # Convert list of embeddings to a single matrix
        embedding_matrix = np.array(self.embeddings)
        
        # Calculate cosine similarity manually with NumPy: (A . B) / (||A|| * ||B||)
        # Normalize vectors
        q_norm = np.linalg.norm(query_embedding)
        m_norms = np.linalg.norm(embedding_matrix, axis=1)
        
        # Dot product
        dot_product = np.dot(embedding_matrix, query_embedding)
        
        # Similarities
        similarities = dot_product / (m_norms * q_norm + 1e-9) # add small epsilon to avoid div by zero

        # Get top_k indices
        top_indices = np.argsort(similarities)[::-1][:top_k]
        
        results = []
        for idx in top_indices:
            results.append((self.chunks[idx], float(similarities[idx])))
            
        return results
