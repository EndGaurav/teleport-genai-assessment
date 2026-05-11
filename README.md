# Senior Gen AI Assessment: Semantic RAG & Vector Search

This repository contains a modular implementation of a local Retrieval-Augmented Generation (RAG) pipeline, designed for Teleport's assessment.

## Project Structure
- `src/`: Core logic for Ingestion, Embedding, Storage, and Retrieval.
- `tests/`: Pytest suite verifying the pipeline and mocking GCP components.
- `benchmark_runner.py`: Script to generate the comparison report.
- `retrieval_benchmark.md`: Detailed comparison of Strategy A vs Strategy B.

## Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the benchmark:
   ```bash
   python benchmark_runner.py
   ```
3. Run tests:
   ```bash
   pytest
   ```

## Design Choices

### 1. Choice of Similarity Metric: Cosine Similarity
I have chosen **Cosine Similarity** over Euclidean distance for this assessment because:
- **Normalization**: It focuses on the orientation (angle) between vectors rather than their magnitude. In NLP, the magnitude of an embedding can sometimes be influenced by document length or frequency, whereas the angle captures semantic meaning more accurately.
- **Robustness**: It is widely standard for text embeddings (like those from Sentence-Transformers or OpenAI) which are often normalized to unit length, making cosine similarity mathematically equivalent to a simplified dot product.

### 2. Retrieval Strategies
- **Strategy A (Direct)**: Uses the user's raw query. This is fast but sensitive to specific keyword overlap or phrasing.
- **Strategy B (Query Expansion)**: Rewrites the query into a more descriptive semantic prompt. This helps bridge the "vocabulary gap" between user queries and indexed chunks.

## Migration Plan: Vertex AI Vector Search (Matching Engine)

To move this local implementation to a production-grade GCP environment:

1. **Data Ingestion**:
   - Use **Cloud Storage (GCS)** to store raw documents.
   - Use **Cloud Functions** or **Dataflow** to trigger the ingestion pipeline.

2. **Embedding Generation**:
   - Replace the local `EmbeddingEngine` with **Vertex AI Text Embeddings API** (`text-embedding-004`).

3. **Vector Storage**:
   - Use **Vertex AI Vector Search**.
   - Create a metadata file (JSONL) in GCS containing the embeddings and original chunk IDs.
   - Create a `MatchingEngineIndex` and deploy it to an `IndexEndpoint`.

4. **Retrieval Logic**:
   - Update `retrieval.py` to use the Vertex AI SDK to query the deployed endpoint.
   - Use **Vertex AI Search (Gen App Builder)** for an even higher-level managed RAG experience if applicable.

5. **LLM Integration**:
   - Use **Gemini 1.5 Pro/Flash** on Vertex AI for the Query Expansion (Strategy B) and for generating the final answer from retrieved chunks.
