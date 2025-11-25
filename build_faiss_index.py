# import json
# import numpy as np
# import faiss
# import os

# # ================================
# # ⚡ PATHS
# # ================================
# EMBEDDINGS_PATH = "embeddings/paper_embeddings.json"
# FAISS_INDEX_PATH = "vector_store/faiss_index.bin"
# METADATA_PATH = "vector_store/metadata.json"

# # Ensure output directory exists
# os.makedirs("vector_store", exist_ok=True)

# # ================================
# # ⚡ LOAD EMBEDDINGS
# # ================================
# print("Loading embeddings...")

# with open(EMBEDDINGS_PATH, "r", encoding="utf-8") as f:
#     papers = json.load(f)

# if not papers:
#     raise ValueError("❌ No embeddings found! Did you run generate_embeddings.py?")

# # ================================
# # ⚡ EXTRACT VECTORS & METADATA
# # ================================
# vectors = []
# metadata = {}

# for i, paper in enumerate(papers):
#     embedding = np.array(paper["embedding"], dtype="float32")
#     vectors.append(embedding)

#     metadata[i] = {
#         "id": paper["id"],
#         "title": paper["title"],
#         "authors": paper["authors"],
#         "categories": paper["categories"],
#         "update_date": paper["update_date"]
#     }

# vectors = np.vstack(vectors)
# dim = vectors.shape[1]

# print(f"Embedding dimension: {dim}")

# # ================================
# # ⚡ CREATE FAISS INDEX
# # ================================
# index = faiss.IndexFlatL2(dim)

# print("Adding vectors to index...")
# index.add(vectors)

# # ================================
# # ⚡ SAVE INDEX + METADATA
# # ================================
# faiss.write_index(index, FAISS_INDEX_PATH)
# print(f"FAISS index saved to: {FAISS_INDEX_PATH}")

# with open(METADATA_PATH, "w", encoding="utf-8") as f:
#     json.dump(metadata, f, indent=2)

# print(f"Metadata saved to: {METADATA_PATH}")

# print("✅ FAISS index build complete!")

import json
import numpy as np
import faiss
import os

# ================================
# ⚡ PATHS
# ================================
EMBEDDINGS_PATH = "embeddings/paper_embeddings.json"  # ✅ Use test file
FAISS_INDEX_PATH = "vector_store/faiss_index.bin"
METADATA_PATH = "vector_store/metadata.json"

# Ensure output directory exists
os.makedirs("vector_store", exist_ok=True)

# ================================
# ⚡ LOAD EMBEDDINGS
# ================================
print("Loading embeddings...")

with open(EMBEDDINGS_PATH, "r", encoding="utf-8") as f:
    papers = json.load(f)

if not papers or len(papers) == 0:
    raise ValueError("❌ No embeddings found! Did you run generate_embeddings_test.py?")

# ================================
# ⚡ EXTRACT VECTORS & METADATA
# ================================
vectors = []
metadata = {}

for i, paper in enumerate(papers):
    embedding = np.array(paper["embedding"], dtype="float32")
    vectors.append(embedding)

    metadata[i] = {
        "id": paper.get("id", ""),
        "title": paper.get("title", ""),
        "authors": paper.get("authors", ""),
        "categories": paper.get("categories", ""),
        "update_date": paper.get("update_date", "")
    }

vectors = np.vstack(vectors)
dim = vectors.shape[1]

print(f"Embedding dimension: {dim}")
print(f"Total vectors: {len(vectors)}")

# ================================
# ⚡ CREATE FAISS INDEX
# ================================
index = faiss.IndexFlatL2(dim)

print("Adding vectors to index...")
index.add(vectors)

# ================================
# ⚡ SAVE INDEX + METADATA
# ================================
faiss.write_index(index, FAISS_INDEX_PATH)
print(f"FAISS index saved to: {FAISS_INDEX_PATH}")

with open(METADATA_PATH, "w", encoding="utf-8") as f:
    json.dump(metadata, f, indent=2)

print(f"Metadata saved to: {METADATA_PATH}")
print("✅ FAISS index build complete!")
