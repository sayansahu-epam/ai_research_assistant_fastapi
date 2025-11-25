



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
OUTPUT_PATH = "embeddings/paper_embeddings.jsonl"  # use JSONL for streaming
os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

# ⚡ Step 3: Load chunks
with open(INPUT_PATH, "r", encoding="utf-8") as f:
    chunks = json.load(f)

print(f"Loaded {len(chunks)} chunks")

# ⚡ Step 4: Parameters for batching
BATCH_SIZE = 500  # Number of chunks per batch

# ⚡ Step 5: Process chunks in batches
with open(OUTPUT_PATH, "a", encoding="utf-8") as f_out:  # append mode
    for batch_start in range(0, len(chunks), BATCH_SIZE):
        batch = chunks[batch_start:batch_start + BATCH_SIZE]
        batch_embeddings = []

        for chunk in batch:
            title = chunk.get("title", "").strip()
            text = chunk.get("chunk_text", "").strip()
            if not title and not text:
                continue  # Skip if no content

            # Combine title + chunk_text for better embeddings
            text_to_embed = f"{title}\n{text}"

            try:
                response = client.embeddings.create(
                    model="text-embedding-3-small-1",
                    input=text_to_embed
                )
                embedding_vector = response.data[0].embedding

                batch_embeddings.append({
                    "id": chunk["id"],
                    "title": title,
                    "authors": chunk.get("authors", ""),
                    "categories": chunk.get("categories", ""),
                    "embedding": embedding_vector
                })
            except Exception as e:
                print(f"❌ Error embedding chunk {chunk.get('id')}: {e}")
                continue

        # ⚡ Step 6: Write each embedding as a line in JSONL
        for emb in batch_embeddings:
            f_out.write(json.dumps(emb) + "\n")

        print(f"✅ Processed batch {batch_start // BATCH_SIZE + 1} ({len(batch_embeddings)} embeddings)")
        sleep(1)  # Optional pause to avoid rate limits

print("🎉 Finished generating embeddings.")
