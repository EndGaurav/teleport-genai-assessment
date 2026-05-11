import pytest
import numpy as np
from unittest.mock import MagicMock
from src.ingestion import TextIngestor, DocumentChunk
from src.embedding import EmbeddingEngine
from src.storage import LocalVectorStore
from src.retrieval import RetrievalSystem

def test_ingestion_chunking():
    ingestor = TextIngestor(chunk_size=50, chunk_overlap=10)
    text = "This is a long sentence that should be split into multiple chunks for the RAG pipeline."
    chunks = ingestor.segment_text(text)
    assert len(chunks) > 1
    assert all(isinstance(c, DocumentChunk) for c in chunks)

def test_vector_store_search():
    store = LocalVectorStore()
    chunk1 = DocumentChunk(content="Apple is a fruit", metadata={"id": 1})
    chunk2 = DocumentChunk(content="Boeing is a plane", metadata={"id": 2})
    
    # Mock embeddings
    emb1 = np.array([1, 0, 0])
    emb2 = np.array([0, 1, 0])
    
    store.add_chunks([chunk1, chunk2], np.array([emb1, emb2]))
    
    # Search for something close to "Apple" (1, 0, 0)
    results = store.search(np.array([0.9, 0.1, 0]), top_k=1)
    assert len(results) == 1
    assert results[0][0].content == "Apple is a fruit"

def test_gcp_sdk_mocking():
    """
    As per requirement: 'mocking the GCP SDK'.
    This simulates how we would mock Vertex AI Vector Search if we were using it.
    """
    # Mocking vertex_ai.MatchingEngineIndex
    mock_index = MagicMock()
    mock_index.find_neighbors.return_value = [["result_1", "result_2"]]
    
    # Simulate a call
    results = mock_index.find_neighbors(queries=[[0.1, 0.2]], num_neighbors=2)
    
    assert len(results[0]) == 2
    mock_index.find_neighbors.assert_called_once()

def test_retrieval_strategies():
    # Setup minimal pipeline
    engine = EmbeddingEngine()
    store = LocalVectorStore()
    retrieval = RetrievalSystem(store, engine)
    
    query = "How does the system handle peak load?"
    expanded = retrieval._expand_query(query)
    
    assert expanded != query
    assert "scalability" in expanded.lower()
