
# import json
# import os

# papers = []
# buffer = ""

# with open("data/processed_papers.json", "r", encoding="utf-8") as f:
#     for line in f:
#         line = line.strip()
#         if not line:
#             continue
#         # Skip array brackets if present
#         if line in ["[", "]"]:
#             continue
#         buffer += line
#         # If line ends with '},' or '}', we likely have a complete JSON object
#         if line.endswith("},") or line.endswith("}"):
#             try:
#                 # Remove trailing comma if present
#                 obj_str = buffer.rstrip(",")
#                 paper = json.loads(obj_str)
#                 papers.append(paper)
#             except json.JSONDecodeError:
#                 pass
#             buffer = ""  # reset for next object

# print(f"Finished loading {len(papers)} papers")

# chunks = []
# CHUNK_SIZE = 500  # Approximate number of words per chunk

# for idx, paper in enumerate(papers):
#     if idx % 5000 == 0:
#         print(f"Chunking paper {idx}...")

#     abstract = paper.get("abstract", "")
#     if not abstract.strip():
#         continue

#     words = abstract.split()
#     for i in range(0, len(words), CHUNK_SIZE):
#         chunk_text = " ".join(words[i:i + CHUNK_SIZE])
#         chunks.append({
#             "id": paper.get("id"),
#             "title": paper.get("title"),
#             "authors": paper.get("authors"),
#             "categories": paper.get("categories"),
#             "chunk_text": chunk_text
#         })

# os.makedirs("data", exist_ok=True)
# with open("data/chunks.json", "w", encoding="utf-8") as f:
#     json.dump(chunks, f, indent=2)

# print(f"Created {len(chunks)} chunks from {len(papers)} papers")



import json
import os

# ⚡ Paths
INPUT_PATH = "data/processed_papers.json"
OUTPUT_PATH = "data/chunks.json"

# Load all processed papers
with open(INPUT_PATH, "r", encoding="utf-8") as f:
    papers = json.load(f)


# ✅ Limit to first 50k papers for faster testing
papers = papers[:50000]



print(f"Finished loading {len(papers)} papers")

chunks = []
CHUNK_SIZE = 500  # Approximate number of words per chunk

for idx, paper in enumerate(papers):
    if idx % 5000 == 0:
        print(f"Chunking paper {idx}...")

    abstract = paper.get("abstract", "")
    if not abstract or not abstract.strip():
        continue

    words = abstract.split()
    for i in range(0, len(words), CHUNK_SIZE):
        chunk_text = " ".join(words[i:i + CHUNK_SIZE])
        chunks.append({
            "id": paper.get("id"),
            "title": paper.get("title"),
            "authors": paper.get("authors"),
            "categories": paper.get("categories"),
            "chunk_text": chunk_text
        })

# Ensure output folder exists
os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

# Save chunks
with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    json.dump(chunks, f, indent=2)

print(f"✅ Created {len(chunks)} chunks from {len(papers)} papers")
