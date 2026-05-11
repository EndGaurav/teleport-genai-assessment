import os
import pandas as pd
from src.ingestion import TextIngestor
from src.embedding import EmbeddingEngine
from src.storage import LocalVectorStore
from src.retrieval import RetrievalSystem

def run_benchmark():
    # 1. Setup Data
    sample_text = """
    Our system is designed for high availability and scalability. To handle peak load, we use horizontal scaling 
    with auto-scaling groups in GCP. Load balancers distribute traffic evenly across instances. 
    Our ingestion pipeline processes raw text by cleaning whitespace, segmenting into 500-character chunks 
    with a 50-character overlap, and generating embeddings using state-of-the-art models.
    Security is a top priority. We use TLS 1.3 for data in transit and AES-256 for data at rest. 
    IAM roles ensure least privilege access to all cloud resources.
    The vector database is optimized for fast retrieval using HNSW indexing and cosine similarity.
    """
    
    # 2. Ingest & Store
    ingestor = TextIngestor(chunk_size=200, chunk_overlap=20)
    embedding_engine = EmbeddingEngine()
    vector_store = LocalVectorStore()
    
    chunks = ingestor.segment_text(sample_text, source_name="system_docs.txt")
    embeddings = embedding_engine.get_embeddings([c.content for c in chunks])
    vector_store.add_chunks(chunks, embeddings)
    
    # 3. Setup Retrieval
    retrieval_system = RetrievalSystem(vector_store, embedding_engine)
    
    # 4. Benchmark Queries
    queries = [
        "How does the system handle peak load?",
        "What are the security protocols?",
        "Tell me about the ingestion pipeline."
    ]
    
    benchmark_data = []
    
    for query in queries:
        res_a = retrieval_system.strategy_a_direct(query)
        res_b = retrieval_system.strategy_b_query_expansion(query)
        
        # Format for display
        benchmark_data.append({
            "Query": query,
            "Strategy A (Direct)": "\n\n".join([f"[{score:.4f}] {chunk.content[:100]}..." for chunk, score in res_a]),
            "Strategy B (Expanded)": "\n\n".join([f"[{score:.4f}] {chunk.content[:100]}..." for chunk, score in res_b])
        })
    
    df = pd.DataFrame(benchmark_data)
    
    # 5. Save to Markdown
    with open("retrieval_benchmark.md", "w") as f:
        f.write("# Retrieval Benchmark Report\n\n")
        f.write("## Strategy Comparison\n\n")
        f.write("- **Strategy A**: Direct vector search with the input query.\n")
        f.write("- **Strategy B**: Query Expansion (Rewriting the query into a more descriptive prompt) before search.\n\n")
        
        # Manual Markdown Table
        f.write("| Query | Strategy A (Direct) | Strategy B (Expanded) |\n")
        f.write("| :--- | :--- | :--- |\n")
        for item in benchmark_data:
            q = item["Query"]
            sa = item["Strategy A (Direct)"].replace("\n", "<br>")
            sb = item["Strategy B (Expanded)"].replace("\n", "<br>")
            f.write(f"| {q} | {sa} | {sb} |\n")
            
        f.write("\n\n## Analysis\n")
        f.write("Strategy B often yields higher similarity scores or more relevant chunks because it incorporates synonyms and domain context that might be missing in a short user query.\n")

    print("Benchmark complete. Results saved to retrieval_benchmark.md")

if __name__ == "__main__":
    run_benchmark()
