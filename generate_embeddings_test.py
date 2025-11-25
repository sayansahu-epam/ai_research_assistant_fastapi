import json
import os
from openai import AzureOpenAI
from time import sleep

# ⚡ Step 1: DIAL API Key and client setup
DIAL_API_KEY = "dial-8cgs24mz11f17skiwogufit8zum"  # Your EPAM DIAL key
client = AzureOpenAI(
    api_key=DIAL_API_KEY,
    api_version="2024-02-01",
    azure_endpoint="https://ai-proxy.lab.epam.com"
)

# ⚡ Step 2: Input and output paths
INPUT_PATH = "data/chunks.json"
OUTPUT_PATH = "embeddings/paper_embeddings_test.json"
os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

# ⚡ Step 3: Read chunks safely (line-by-line parser)
chunks = []
buffer = ""
with open(INPUT_PATH, "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line or line in ["[", "]"]:
            continue
        buffer += line
        if line.endswith("},") or line.endswith("}"):
            try:
                obj_str = buffer.rstrip(",")
                chunk = json.loads(obj_str)
                chunks.append(chunk)
            except json.JSONDecodeError:
                pass
            buffer = ""  # reset for next object
        if len(chunks) >= 1000:  # stop after 10k chunks
            break

print(f"Loaded {len(chunks)} chunks for test run")

# ⚡ Step 4: Parameters for batching
BATCH_SIZE = 500
embeddings_data = []

# ⚡ Step 5: Process chunks in batches
for batch_start in range(0, len(chunks), BATCH_SIZE):
    batch = chunks[batch_start:batch_start + BATCH_SIZE]

    for chunk in batch:
        title = chunk.get("title", "").strip()
        text = chunk.get("chunk_text", "").strip()
        if not title and not text:
            continue

        text_to_embed = f"{title}\n{text}"
        response = client.embeddings.create(
            model="text-embedding-3-small-1",
            input=text_to_embed
        )

        embedding_vector = response.data[0].embedding
        embeddings_data.append({
            "id": chunk["id"],
            "title": title,
            "authors": chunk.get("authors", ""),
            "categories": chunk.get("categories", ""),
            "chunk_text": text,
            "embedding": embedding_vector
        })

    # ⚡ Step 6: Save intermediate results after each batch
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(embeddings_data, f)

    print(f"Processed batch {batch_start // BATCH_SIZE + 1}: {len(batch)} chunks")
    sleep(1)  # Optional pause to avoid rate limits

print(f"✅ Finished generating embeddings for {len(embeddings_data)} chunks (test run).")





# import json
# import os
# from openai import AzureOpenAI

# # ================================
# # ⚡ CONFIG
# # ================================
# DIAL_API_KEY = "dial-8cgs24mz11f17skiwogufit8zum"
# AZURE_ENDPOINT = "https://ai-proxy.lab.epam.com"

# EMBEDDING_MODEL = "text-embedding-3-small-1"
# INPUT_CHUNKS_PATH = "chunks.json"
# OUTPUT_EMBEDDINGS_PATH = "embeddings/paper_embeddings_test.json"

# BATCH_SIZE = 500
# MAX_CHUNKS = 1000 # limit for test run

# client = AzureOpenAI(
#     api_key=DIAL_API_KEY,
#     api_version="2024-02-01",
#     azure_endpoint=AZURE_ENDPOINT
# )

# # ================================
# # ⚡ LOAD CHUNKS
# # ================================
# print("Loading chunks...")

# with open(INPUT_CHUNKS_PATH, "r", encoding="utf-8") as f:
#     chunks = json.load(f)

# if not chunks or len(chunks) == 0:
#     raise ValueError("❌ No chunks found! Run chunk_abstracts.py first.")

# chunks = chunks[:MAX_CHUNKS]
# print(f"Loaded {len(chunks)} chunks for test run")

# # ================================
# # ⚡ EMBEDDING GENERATION
# # ================================
# embeddings = []
# for i in range(0, len(chunks), BATCH_SIZE):
#     batch = chunks[i:i + BATCH_SIZE]
#     texts = [c["text"] for c in batch]

#     resp = client.embeddings.create(model=EMBEDDING_MODEL, input=texts)

#     for j, item in enumerate(batch):
#         emb = resp.data[j].embedding
#         record = {
#             "id": item.get("id", ""),
#             "title": item.get("title", ""),
#             "authors": item.get("authors", []),
#             "categories": item.get("categories", []),
#             "update_date": item.get("update_date", ""),
#             "chunk_text": item.get("text", ""),   # ✅ Added actual chunk text
#             "embedding": emb
#         }
#         embeddings.append(record)

#     print(f"Processed batch {(i // BATCH_SIZE) + 1}: {len(batch)} chunks")

# # ================================
# # ⚡ SAVE OUTPUT
# # ================================
# os.makedirs("embeddings", exist_ok=True)

# with open(OUTPUT_EMBEDDINGS_PATH, "w", encoding="utf-8") as f:
#     json.dump(embeddings, f, indent=2)

# print(f"✅ Finished generating embeddings for {len(embeddings)} chunks (test run).")
# print(f"Embeddings saved to: {OUTPUT_EMBEDDINGS_PATH}")
