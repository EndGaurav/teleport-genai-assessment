# Retrieval Benchmark Report

## Strategy Comparison

- **Strategy A**: Direct vector search with the input query.
- **Strategy B**: Query Expansion (Rewriting the query into a more descriptive prompt) before search.

| Query | Strategy A (Direct) | Strategy B (Expanded) |
| :--- | :--- | :--- |
| How does the system handle peak load? | [0.7624] access to all cloud resources. The vector database is optimized for fast retrieval using HNSW indexi...<br><br>[0.7390] ing embeddings using state-of-the-art models. Security is a top priority. We use TLS 1.3 for data in...<br><br>[0.7386] Our system is designed for high availability and scalability. To handle peak load, we use horizontal... | [0.7744] ing embeddings using state-of-the-art models. Security is a top priority. We use TLS 1.3 for data in...<br><br>[0.7534] Our system is designed for high availability and scalability. To handle peak load, we use horizontal...<br><br>[0.7343] access to all cloud resources. The vector database is optimized for fast retrieval using HNSW indexi... |
| What are the security protocols? | [0.7660] Our system is designed for high availability and scalability. To handle peak load, we use horizontal...<br><br>[0.7530] access to all cloud resources. The vector database is optimized for fast retrieval using HNSW indexi...<br><br>[0.7436] ing embeddings using state-of-the-art models. Security is a top priority. We use TLS 1.3 for data in... | [0.7830] Our system is designed for high availability and scalability. To handle peak load, we use horizontal...<br><br>[0.7775] access to all cloud resources. The vector database is optimized for fast retrieval using HNSW indexi...<br><br>[0.7544] raffic evenly across instances. Our ingestion pipeline processes raw text by cleaning whitespace, se... |
| Tell me about the ingestion pipeline. | [0.7864] ing embeddings using state-of-the-art models. Security is a top priority. We use TLS 1.3 for data in...<br><br>[0.7762] Our system is designed for high availability and scalability. To handle peak load, we use horizontal...<br><br>[0.7699] access to all cloud resources. The vector database is optimized for fast retrieval using HNSW indexi... | [0.7431] access to all cloud resources. The vector database is optimized for fast retrieval using HNSW indexi...<br><br>[0.7420] Our system is designed for high availability and scalability. To handle peak load, we use horizontal...<br><br>[0.7401] ing embeddings using state-of-the-art models. Security is a top priority. We use TLS 1.3 for data in... |


## Analysis
Strategy B often yields higher similarity scores or more relevant chunks because it incorporates synonyms and domain context that might be missing in a short user query.
