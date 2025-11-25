# import json
# from sentence_transformers import SentenceTransformer

# # Load chunks
# with open("data/chunks.json", "r", encoding="utf-8") as f:
#     chunks = json.load(f)

# # Load pre-trained model
# model = SentenceTransformer('all-MiniLM-L6-v2')

# embeddings = []

# for chunk in chunks:
#     vector = model.encode(chunk["chunk_text"])
#     embeddings.append({
#         "id": chunk["id"],
#         "title": chunk["title"],
#         "authors": chunk["authors"],
#         "categories": chunk["categories"],
#         "chunk_text": chunk["chunk_text"],
#         "embedding": vector.tolist()  # convert numpy array to list for JSON saving
#     })

# # Save embeddings (optional: for testing)
# with open("data/chunks_embeddings.json", "w", encoding="utf-8") as f:
#     json.dump(embeddings, f, indent=2)

# print(f"Generated embeddings for {len(embeddings)} chunks")




# import json
# import os
# from openai import AzureOpenAI

# # ⚡ Step 1: DIAL API Key and client setup
# DIAL_API_KEY = "dial-8cgs24mz11f17skiwogufit8zum"  # Your EPAM DIAL key
# client = AzureOpenAI(
#     api_key=DIAL_API_KEY,
#     api_version="2024-02-01",
#     azure_endpoint="https://ai-proxy.lab.epam.com"
# )

# # ⚡ Step 2: Input and output paths
# INPUT_PATH = "data/processed_papers.json"
# OUTPUT_PATH = "embeddings/paper_embeddings.json"

# os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

# # ⚡ Step 3: Read processed papers
# with open(INPUT_PATH, "r", encoding="utf-8") as f:
#     papers = json.load(f)

# # ⚡ Step 4: Generate embeddings
# embeddings_data = []

# for i, paper in enumerate(papers):
#     abstract = paper.get("abstract", "")
#     if not abstract.strip():
#         continue

#     response = client.embeddings.create(
#         model="text-embedding-3-small",
#         input=abstract
#     )

#     embedding_vector = response.data[0].embedding
#     embeddings_data.append({
#         "id": paper["id"],
#         "title": paper["title"],
#         "authors": paper["authors"],
#         "categories": paper["categories"],
#         "update_date": paper["update_date"],
#         "embedding": embedding_vector
#     })

#     # Optional: log progress
#     if (i + 1) % 100 == 0:
#         print(f"Processed {i + 1}/{len(papers)} papers")

# # ⚡ Step 5: Save embeddings
# with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
#     json.dump(embeddings_data, f)

# print(f"Generated embeddings for {len(embeddings_data)} papers and saved to {OUTPUT_PATH}")





# import json
# import os
# from openai import AzureOpenAI
# from time import sleep

# # ⚡ Step 1: DIAL API Key and client setup
# DIAL_API_KEY = "dial-8cgs24mz11f17skiwogufit8zum"  # Your EPAM DIAL key
# client = AzureOpenAI(
#     api_key=DIAL_API_KEY,
#     api_version="2024-02-01",
#     azure_endpoint="https://ai-proxy.lab.epam.com"
# )

# # ⚡ Step 2: Input and output paths
# INPUT_PATH = "data/processed_papers.json"
# OUTPUT_PATH = "embeddings/paper_embeddings.json"
# os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

# # ⚡ Step 3: Read processed papers
# with open(INPUT_PATH, "r", encoding="utf-8") as f:
#     papers = json.load(f)

# # ⚡ Step 4: Parameters for batching
# BATCH_SIZE = 500  # Number of papers per batch
# embeddings_data = []

# # ⚡ Step 5: Process in batches
# for batch_start in range(0, len(papers), BATCH_SIZE):
#     batch = papers[batch_start:batch_start + BATCH_SIZE]

#     for paper in batch:
#         abstract = paper.get("abstract", "")
#         if not abstract.strip():
#             continue

#         # Generate embedding
#         response = client.embeddings.create(
#             model="text-embedding-3-small",
#             input=abstract
#         )

#         embedding_vector = response.data[0].embedding
#         embeddings_data.append({
#             "id": paper["id"],
#             "title": paper["title"],
#             "authors": paper["authors"],
#             "categories": paper["categories"],
#             "update_date": paper["update_date"],
#             "embedding": embedding_vector
#         })

#     # ⚡ Step 6: Save intermediate results after each batch
#     with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
#         json.dump(embeddings_data, f)

#     print(f"Processed batch {batch_start // BATCH_SIZE + 1}: {len(batch)} papers")
#     sleep(1)  # optional pause to avoid rate limits

# print(f"✅ Finished generating embeddings for {len(embeddings_data)} papers.")




# import json
# import os
# from openai import AzureOpenAI
# from time import sleep

# # ⚡ Step 1: DIAL API Key and client setup
# DIAL_API_KEY = "dial-8cgs24mz11f17skiwogufit8zum"  # Your EPAM DIAL key
# client = AzureOpenAI(
#     api_key=DIAL_API_KEY,
#     api_version="2024-02-01",
#     azure_endpoint="https://ai-proxy.lab.epam.com"
# )

# # ⚡ Step 2: Input and output paths
# INPUT_PATH = "data/processed_papers.json"
# OUTPUT_PATH = "embeddings/paper_embeddings.json"
# os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

# # ⚡ Step 3: Read processed papers
# with open(INPUT_PATH, "r", encoding="utf-8") as f:
#     papers = json.load(f)

# # ⚡ Step 4: Parameters for batching
# BATCH_SIZE = 500  # Number of papers per batch
# embeddings_data = []

# # ⚡ Step 5: Process papers in batches
# for batch_start in range(0, len(papers), BATCH_SIZE):
#     batch = papers[batch_start:batch_start + BATCH_SIZE]

#     for paper in batch:
#         title = paper.get("title", "").strip()
#         abstract = paper.get("abstract", "").strip()
#         if not title and not abstract:
#             continue  # Skip if no content

#         # Combine title + abstract for better embeddings
#         text_to_embed = f"{title}\n{abstract}"

#         # ⚡ Generate embedding using correct DIAL model
#         response = client.embeddings.create(
#             model="text-embedding-3-small-1",
#             input=text_to_embed
#         )

#         embedding_vector = response.data[0].embedding
#         embeddings_data.append({
#             "id": paper["id"],
#             "title": title,
#             "authors": paper["authors"],
#             "categories": paper["categories"],
#             "update_date": paper["update_date"],
#             "embedding": embedding_vector
#         })

#     # ⚡ Step 6: Save intermediate results after each batch
#     with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
#         json.dump(embeddings_data, f)

#     print(f"Processed batch {batch_start // BATCH_SIZE + 1}: {len(batch)} papers")
#     sleep(1)  # Optional pause to avoid rate limits

# print(f"✅ Finished generating embeddings for {len(embeddings_data)} papers.")









# import json
# import os
# from openai import AzureOpenAI
# from time import sleep

# # ⚡ Step 1: DIAL API Key and client setup
# DIAL_API_KEY = "dial-8cgs24mz11f17skiwogufit8zum"  # Your EPAM DIAL key
# client = AzureOpenAI(
#     api_key=DIAL_API_KEY,
#     api_version="2024-02-01",
#     azure_endpoint="https://ai-proxy.lab.epam.com"
# )

# # ⚡ Step 2: Input and output paths
# INPUT_PATH = "data/chunks.json"   # <-- use chunks.json, not processed_papers.json
# OUTPUT_PATH = "embeddings/paper_embeddings.json"
# os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

# # ⚡ Step 3: Read chunks safely (line-by-line parser)
# chunks = []
# buffer = ""
# with open(INPUT_PATH, "r", encoding="utf-8") as f:
#     for line in f:
#         line = line.strip()
#         if not line or line in ["[", "]"]:
#             continue
#         buffer += line
#         if line.endswith("},") or line.endswith("}"):
#             try:
#                 obj_str = buffer.rstrip(",")
#                 chunk = json.loads(obj_str)
#                 chunks.append(chunk)
#             except json.JSONDecodeError:
#                 pass
#             buffer = ""  # reset for next object

# print(f"Loaded {len(chunks)} chunks")

# # ⚡ Step 4: Parameters for batching
# BATCH_SIZE = 500  # Number of chunks per batch
# embeddings_data = []

# # ⚡ Step 5: Process chunks in batches
# for batch_start in range(0, len(chunks), BATCH_SIZE):
#     batch = chunks[batch_start:batch_start + BATCH_SIZE]

#     for chunk in batch:
#         title = chunk.get("title", "").strip()
#         text = chunk.get("chunk_text", "").strip()
#         if not title and not text:
#             continue  # Skip if no content

#         # Combine title + chunk_text for better embeddings
#         text_to_embed = f"{title}\n{text}"

#         # ⚡ Generate embedding using correct DIAL model
#         response = client.embeddings.create(
#             model="text-embedding-3-small-1",
#             input=text_to_embed
#         )

#         embedding_vector = response.data[0].embedding
#         embeddings_data.append({
#             "id": chunk["id"],
#             "title": title,
#             "authors": chunk.get("authors", ""),
#             "categories": chunk.get("categories", ""),
#             "embedding": embedding_vector
#         })

#     # ⚡ Step 6: Save intermediate results after each batch
#     with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
#         json.dump(embeddings_data, f)

#     print(f"Processed batch {batch_start // BATCH_SIZE + 1}: {len(batch)} chunks")
#     sleep(1)  # Optional pause to avoid rate limits

# print(f"✅ Finished generating embeddings for {len(embeddings_data)} chunks.")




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
