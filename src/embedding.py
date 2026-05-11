from typing import List
import numpy as np

try:
    from sentence_transformers import SentenceTransformer
    HAS_ST = True
except ImportError:
    HAS_ST = False

class EmbeddingEngine:
    def __init__(self, model_name: str = 'all-MiniLM-L6-v2'):
        if HAS_ST:
            self.model = SentenceTransformer(model_name)
        else:
            print("WARNING: sentence-transformers not found. Using Mock Embedding Engine.")
            self.model = None

    def get_embeddings(self, texts: List[str]) -> np.ndarray:
        if HAS_ST:
            return np.array(self.model.encode(texts))
        
        # Mock: Generate a deterministic 384-d vector (MiniLM size) based on string hash
        mock_embs = []
        for text in texts:
            np.random.seed(hash(text) % (2**32))
            mock_embs.append(np.random.rand(384))
        return np.array(mock_embs)

    def get_query_embedding(self, query: str) -> np.ndarray:
        if HAS_ST:
            return self.model.encode([query])[0]
        
        np.random.seed(hash(query) % (2**32))
        return np.random.rand(384)
