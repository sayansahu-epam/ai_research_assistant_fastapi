import faiss
import numpy as np
import json
from sentence_transformers import SentenceTransformer

# Load FAISS index
index = faiss.read_index("data/faiss_index.index")

# Load chunks metadata
with open("data/chunks_embeddings.json", "r", encoding="utf-8") as f:
    chunks = json.load(f)

# Load embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

def search_query(query, top_k=5):
    # Convert query to embedding
    query_vector = model.encode(query).astype('float32')
    query_vector = np.expand_dims(query_vector, axis=0)

    # Search FAISS
    distances, indices = index.search(query_vector, top_k)

    results = []
    for i, idx in enumerate(indices[0]):
        chunk = chunks[idx]
        results.append({
            "title": chunk["title"],
            "authors": chunk["authors"],
            "categories": chunk["categories"],
            "chunk_text": chunk["chunk_text"],
            "distance": float(distances[0][i])
        })
    return results

# Example usage
if __name__ == "__main__":
    query = "What are the latest developments in transformer architectures?"
    results = search_query(query, top_k=3)
    for r in results:
        print("\nTitle:", r["title"])
        print("Authors:", r["authors"])
        print("Distance:", r["distance"])
        print("Text snippet:", r["chunk_text"][:300], "...")
