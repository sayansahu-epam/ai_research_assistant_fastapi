# import json
# import faiss
# import numpy as np
# import os

# # Load embeddings
# with open("data/chunks_embeddings.json", "r", encoding="utf-8") as f:
#     chunks = json.load(f)

# # Get dimension of embeddings
# d = len(chunks[0]["embedding"])
# print(f"Embedding dimension: {d}")

# # Create FAISS index (FlatL2)
# index = faiss.IndexFlatL2(d)

# # Convert embeddings to numpy array
# embeddings_matrix = np.array([chunk["embedding"] for chunk in chunks], dtype='float32')

# # Add embeddings to the index
# index.add(embeddings_matrix)

# print(f"Number of vectors in FAISS index: {index.ntotal}")

# # Optional: save the index for later use
# os.makedirs("data", exist_ok=True)
# faiss.write_index(index, "data/faiss_index.index")
# print("FAISS index saved to data/faiss_index.index")




import faiss
import json
import os
import numpy as np

# ⚡ Step 1: Paths
EMBEDDINGS_PATH = "embeddings/paper_embeddings.json"
INDEX_PATH = "embeddings/faiss_index.index"

# ⚡ Step 2: Load embeddings
with open(EMBEDDINGS_PATH, "r", encoding="utf-8") as f:
    papers = json.load(f)

if len(papers) == 0:
    raise ValueError("No embeddings found. Make sure generate_embeddings.py ran successfully.")

# ⚡ Step 3: Prepare FAISS vectors
embedding_dim = len(papers[0]["embedding"])  # get dimension from first embedding
index = faiss.IndexFlatL2(embedding_dim)  # L2 distance
ids = []

vectors = []
for i, paper in enumerate(papers):
    vectors.append(np.array(paper["embedding"], dtype=np.float32))
    ids.append(paper["id"])

vectors = np.stack(vectors)

# ⚡ Step 4: Add vectors to FAISS index
index.add(vectors)
print(f"✅ Added {index.ntotal} embeddings to FAISS index.")

# ⚡ Step 5: Save FAISS index and metadata
faiss.write_index(index, INDEX_PATH)
metadata_path = "embeddings/paper_metadata.json"
with open(metadata_path, "w", encoding="utf-8") as f:
    json.dump(papers, f)

print(f"✅ FAISS index saved to {INDEX_PATH}")
print(f"✅ Metadata saved to {metadata_path}")
