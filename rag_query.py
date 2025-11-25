# """
# Full Production RAG Query Engine
# --------------------------------
# - Loads FAISS index + metadata + embeddings
# - Embeds the incoming user query
# - FAISS ANN top-k retrieval
# - Reranks using cosine similarity
# - Builds high-quality context
# - Supports continuous chat history (like ChatGPT)
# - Calls EPAM DIAL GPT-4o-mini
# """
# import os
# import json
# import faiss
# import numpy as np
# from openai import AzureOpenAI

# # =======================
# # CONFIG
# # =======================
# DIAL_API_KEY = "dial-8cgs24mz11f17skiwogufit8zum"
# AZURE_ENDPOINT = "https://ai-proxy.lab.epam.com"

# DEPLOYMENT_NAME = "gpt-4o-mini-2024-07-18"     # Chat LLM
# EMBEDDING_MODEL = "text-embedding-3-small-1"   # Correct embedding deployment name

# FAISS_INDEX_PATH = "vector_store/faiss_index.bin"
# METADATA_PATH = "vector_store/metadata.json"
# EMBEDDINGS_JSON = "embeddings/paper_embeddings.json"

# FAISS_TOP_K = 50
# RERANK_TOP_K = 5
# MAX_CONTEXT_CHARS = 3500   # slight increase for better answers

# client = AzureOpenAI(
#     api_key=DIAL_API_KEY,
#     api_version="2024-02-01",
#     azure_endpoint=AZURE_ENDPOINT
# )

# # =======================
# # UTILITIES
# # =======================
# def load_faiss_index():
#     if not os.path.exists(FAISS_INDEX_PATH):
#         raise FileNotFoundError("FAISS index missing! Run build_faiss_index.py first.")
#     return faiss.read_index(FAISS_INDEX_PATH)


# def load_embeddings_list():
#     if not os.path.exists(EMBEDDINGS_JSON):
#         raise FileNotFoundError("paper_embeddings.json missing! Run generate_embeddings.py first.")
#     with open(EMBEDDINGS_JSON, "r", encoding="utf-8") as f:
#         return json.load(f)


# def embed_text(text):
#     """Embed text using EPAM DIAL embeddings."""
#     resp = client.embeddings.create(model=EMBEDDING_MODEL, input=text)
#     emb = np.array(resp.data[0].embedding, dtype=np.float32)
#     return emb


# def cosine_sim(a, b):
#     if a is None or b is None:
#         return -1
#     na = np.linalg.norm(a)
#     nb = np.linalg.norm(b)
#     if na == 0 or nb == 0:
#         return -1
#     return float(np.dot(a, b) / (na * nb))

# # =======================
# # CORE RAG FUNCTION
# # =======================
# def search_and_answer(query, chat_history=None, faiss_top_k=FAISS_TOP_K, rerank_k=RERANK_TOP_K):

#     if not query or not query.strip():
#         return "Please enter a valid question.", []

#     index = load_faiss_index()
#     papers = load_embeddings_list()

#     # 1) Embed query
#     q_vec = embed_text(query)
#     q_vec = np.expand_dims(q_vec, axis=0)

#     # 2) FAISS ANN search
#     k = min(faiss_top_k, index.ntotal)
#     distances, indices = index.search(q_vec, k)
#     distances = distances[0]
#     indices = indices[0]

#     # 3) Re-rank using cosine similarity
#     candidates = []
#     for idx in indices:
#         if idx < 0 or idx >= len(papers):
#             continue
#         paper = papers[idx]
#         emb = np.array(paper["embedding"], dtype=np.float32)
#         sim = cosine_sim(q_vec.flatten(), emb)
#         candidates.append((idx, sim, paper))

#     candidates.sort(key=lambda x: x[1], reverse=True)
#     top = candidates[:rerank_k]

#     if not top:
#         return "No relevant documents found in the dataset.", []

#     # 4) Context building
#     context_chunks = []
#     sources = []
#     total_chars = 0

#     for rank, (idx, sim, paper) in enumerate(top, start=1):
#         title = paper.get("title", "No Title")
#         authors = paper.get("authors", [])
#         if isinstance(authors, list):
#             authors = ", ".join(authors)

#         content = paper.get("abstract") or paper.get("chunk_text") or ""
#         if not content.strip():
#             continue

#         block = f"[{rank}] Title: {title}\nAuthors: {authors}\nContent: {content}\n"

#         if total_chars + len(block) > MAX_CONTEXT_CHARS:
#             break

#         context_chunks.append(block)
#         total_chars += len(block)

#         sources.append({
#             "title": title,
#             "authors": authors,
#             "index": idx,
#             "score": float(sim)
#         })

#     if not context_chunks:
#         return "No relevant documents found in the dataset.", []

#     context = "\n\n".join(context_chunks)

#     # 5) Prepare messages
#     system_msg = {
#         "role": "system",
#         "content": (
#             "You are a highly reliable research assistant. Use ONLY the provided CONTEXT. "
#             "If something is not in the context, say 'I cannot find it in the provided documents.' "
#             "Cite sources using [1], [2], ... based on context ordering."
#         )
#     }

#     messages = [system_msg]

#     if chat_history:
#         messages.extend(chat_history)

#     messages.append({
#         "role": "user",
#         "content": (
#             f"CONTEXT:\n{context}\n\n"
#             f"QUESTION: {query}\n\n"
#             "Answer using ONLY the context, with citations like [1], [2], etc."
#         )
#     })

#     # 6) LLM Call
#     try:
#         resp = client.chat.completions.create(
#             model=DEPLOYMENT_NAME,
#             temperature=0.0,
#             messages=messages,
#             max_tokens=800
#         )
#         answer = resp.choices[0].message.content.strip()
#     except Exception as e:
#         return f"❌ Error calling EPAM DIAL API: {e}", sources

#     return answer, sources

# # =======================
# # CLI Test
# # =======================
# if __name__ == "__main__":
#     q = "What techniques reduce hallucinations in LLMs?"
#     ans, src = search_and_answer(q)
#     print("\n=== ANSWER ===\n")
#     print(ans)
#     print("\n=== SOURCES ===\n")
#     for s in src:
#         print(s)





# """
# Full Production RAG Query Engine
# --------------------------------
# - Loads FAISS index + metadata + embeddings
# - Embeds the incoming user query
# - FAISS ANN top-k retrieval
# - Reranks using cosine similarity
# - Builds high-quality context
# - Supports continuous chat history (like ChatGPT)
# - Calls EPAM DIAL GPT-4o-mini
# """
# import os
# import json
# import faiss
# import numpy as np
# from openai import AzureOpenAI

# # =======================
# # CONFIG
# # =======================
# DIAL_API_KEY = "dial-8cgs24mz11f17skiwogufit8zum"
# AZURE_ENDPOINT = "https://ai-proxy.lab.epam.com"

# DEPLOYMENT_NAME = "gpt-4o-mini-2024-07-18"     # Chat LLM
# EMBEDDING_MODEL = "text-embedding-3-small-1"   # Embedding model

# FAISS_INDEX_PATH = "vector_store/faiss_index.bin"
# METADATA_PATH = "vector_store/metadata.json"
# EMBEDDINGS_JSON = "embeddings/paper_embeddings_test.json"  # ✅ Use test embeddings

# FAISS_TOP_K = 50
# RERANK_TOP_K = 5
# MAX_CONTEXT_CHARS = 3500   # context size limit

# client = AzureOpenAI(
#     api_key=DIAL_API_KEY,
#     api_version="2024-02-01",
#     azure_endpoint=AZURE_ENDPOINT
# )

# # =======================
# # UTILITIES
# # =======================
# def load_faiss_index():
#     if not os.path.exists(FAISS_INDEX_PATH):
#         raise FileNotFoundError("❌ FAISS index missing! Run build_faiss_index.py first.")
#     return faiss.read_index(FAISS_INDEX_PATH)


# def load_embeddings_list():
#     if not os.path.exists(EMBEDDINGS_JSON):
#         raise FileNotFoundError("❌ paper_embeddings_test.json missing! Run generate_embeddings_test.py first.")
#     with open(EMBEDDINGS_JSON, "r", encoding="utf-8") as f:
#         return json.load(f)


# def embed_text(text):
#     """Embed text using EPAM DIAL embeddings."""
#     resp = client.embeddings.create(model=EMBEDDING_MODEL, input=text)
#     emb = np.array(resp.data[0].embedding, dtype=np.float32)
#     return emb


# def cosine_sim(a, b):
#     if a is None or b is None:
#         return -1
#     na = np.linalg.norm(a)
#     nb = np.linalg.norm(b)
#     if na == 0 or nb == 0:
#         return -1
#     return float(np.dot(a, b) / (na * nb))

# # =======================
# # CORE RAG FUNCTION
# # =======================
# def search_and_answer(query, chat_history=None, faiss_top_k=FAISS_TOP_K, rerank_k=RERANK_TOP_K):

#     if not query or not query.strip():
#         return "Please enter a valid question.", []

#     print("🔍 Embedding query and retrieving context...")

#     index = load_faiss_index()
#     papers = load_embeddings_list()

#     # 1) Embed query
#     q_vec = embed_text(query)
#     q_vec = np.expand_dims(q_vec, axis=0)

#     # 2) FAISS ANN search
#     k = min(faiss_top_k, index.ntotal)
#     distances, indices = index.search(q_vec, k)
#     distances = distances[0]
#     indices = indices[0]

#     # 3) Re-rank using cosine similarity
#     candidates = []
#     for idx in indices:
#         if idx < 0 or idx >= len(papers):
#             continue
#         paper = papers[idx]
#         emb = np.array(paper["embedding"], dtype=np.float32)
#         sim = cosine_sim(q_vec.flatten(), emb)
#         candidates.append((idx, sim, paper))

#     candidates.sort(key=lambda x: x[1], reverse=True)
#     top = candidates[:rerank_k]

#     if not top:
#         return "No relevant documents found in the dataset.", []

#     # 4) Context building
#     context_chunks = []
#     sources = []
#     total_chars = 0

#     for rank, (idx, sim, paper) in enumerate(top, start=1):
#         title = paper.get("title", "No Title")
#         authors = paper.get("authors", [])
#         if isinstance(authors, list):
#             authors = ", ".join(authors)

#         # ✅ Fix: use chunk_text if present, else title
#         content = paper.get("chunk_text") or paper.get("title") or ""
#         if not content.strip():
#             continue

#         block = f"[{rank}] Title: {title}\nAuthors: {authors}\nContent: {content}\n"

#         if total_chars + len(block) > MAX_CONTEXT_CHARS:
#             break

#         context_chunks.append(block)
#         total_chars += len(block)

#         sources.append({
#             "title": title,
#             "authors": authors,
#             "index": idx,
#             "score": float(sim)
#         })

#     if not context_chunks:
#         return "No relevant documents found in the dataset.", []

#     context = "\n\n".join(context_chunks)

#     # 5) Prepare messages
#     system_msg = {
#         "role": "system",
#         "content": (
#             "You are a highly reliable research assistant. Use ONLY the provided CONTEXT. "
#             "If something is not in the context, say 'I cannot find it in the provided documents.' "
#             "Cite sources using [1], [2], ... based on context ordering."
#         )
#     }

#     messages = [system_msg]

#     if chat_history:
#         messages.extend(chat_history)

#     messages.append({
#         "role": "user",
#         "content": (
#             f"CONTEXT:\n{context}\n\n"
#             f"QUESTION: {query}\n\n"
#             "Answer using ONLY the context, with citations like [1], [2], etc."
#         )
#     })

#     # 6) LLM Call
#     try:
#         resp = client.chat.completions.create(
#             model=DEPLOYMENT_NAME,
#             temperature=0.0,
#             messages=messages,
#             max_tokens=800
#         )
#         answer = resp.choices[0].message.content.strip()
#     except Exception as e:
#         return f"❌ Error calling EPAM DIAL API: {e}", sources

#     return answer, sources

# # =======================
# # CLI Test
# # =======================
# if __name__ == "__main__":
#     q = "What techniques reduce hallucinations in LLMs?"
#     ans, src = search_and_answer(q)
#     print("\n=== ANSWER ===\n")
#     print(ans)
#     print("\n=== SOURCES ===\n")
#     for s in src:
#         print(s)




"""
Full Production RAG Query Engine
--------------------------------
- Loads FAISS index + metadata + embeddings
- Embeds the incoming user query
- FAISS ANN top-k retrieval
- Reranks using cosine similarity
- Builds high-quality context
- Supports continuous chat history (like ChatGPT)
- Calls EPAM DIAL GPT-4o-mini
"""
# import os
# import json
# import faiss
# import numpy as np
# from openai import AzureOpenAI

# # =======================
# # CONFIG
# # =======================
# DIAL_API_KEY = "dial-8cgs24mz11f17skiwogufit8zum"
# AZURE_ENDPOINT = "https://ai-proxy.lab.epam.com"

# DEPLOYMENT_NAME = "gpt-4o-mini-2024-07-18"     # Chat LLM
# EMBEDDING_MODEL = "text-embedding-3-small-1"   # Embedding model

# FAISS_INDEX_PATH = "vector_store/faiss_index.bin"
# METADATA_PATH = "vector_store/metadata.json"
# EMBEDDINGS_JSON = "embeddings/paper_embeddings_test.json"  # ✅ Use test embeddings

# FAISS_TOP_K = 50
# RERANK_TOP_K = 5
# MAX_CONTEXT_CHARS = 3500   # context size limit

# client = AzureOpenAI(
#     api_key=DIAL_API_KEY,
#     api_version="2024-02-01",
#     azure_endpoint=AZURE_ENDPOINT
# )

# # =======================
# # UTILITIES
# # =======================
# def load_faiss_index():
#     if not os.path.exists(FAISS_INDEX_PATH):
#         raise FileNotFoundError("❌ FAISS index missing! Run build_faiss_index.py first.")
#     return faiss.read_index(FAISS_INDEX_PATH)


# def load_embeddings_list():
#     if not os.path.exists(EMBEDDINGS_JSON):
#         raise FileNotFoundError("❌ paper_embeddings_test.json missing! Run generate_embeddings_test.py first.")
#     with open(EMBEDDINGS_JSON, "r", encoding="utf-8") as f:
#         return json.load(f)


# def embed_text(text):
#     """Embed text using EPAM DIAL embeddings."""
#     resp = client.embeddings.create(model=EMBEDDING_MODEL, input=text)
#     emb = np.array(resp.data[0].embedding, dtype=np.float32)
#     return emb


# def cosine_sim(a, b):
#     if a is None or b is None:
#         return -1
#     na = np.linalg.norm(a)
#     nb = np.linalg.norm(b)
#     if na == 0 or nb == 0:
#         return -1
#     return float(np.dot(a, b) / (na * nb))

# # =======================
# # CORE RAG FUNCTION
# # =======================
# def search_and_answer(query, chat_history=None, faiss_top_k=FAISS_TOP_K, rerank_k=RERANK_TOP_K):

#     if not query or not query.strip():
#         return "Please enter a valid question.", []

#     print("🔍 Embedding query and retrieving context...")

#     index = load_faiss_index()
#     papers = load_embeddings_list()

#     # 1) Embed query
#     q_vec = embed_text(query)
#     q_vec = np.expand_dims(q_vec, axis=0)

#     # 2) FAISS ANN search
#     k = min(faiss_top_k, index.ntotal)
#     distances, indices = index.search(q_vec, k)
#     distances = distances[0]
#     indices = indices[0]

#     # 3) Re-rank using cosine similarity
#     candidates = []
#     for idx in indices:
#         if idx < 0 or idx >= len(papers):
#             continue
#         paper = papers[idx]
#         emb = np.array(paper["embedding"], dtype=np.float32)
#         sim = cosine_sim(q_vec.flatten(), emb)
#         candidates.append((idx, sim, paper))

#     candidates.sort(key=lambda x: x[1], reverse=True)
#     top = candidates[:rerank_k]

#     if not top:
#         return "No relevant documents found in the dataset.", []

#     # 4) Context building
#     context_chunks = []
#     sources = []
#     total_chars = 0

#     for rank, (idx, sim, paper) in enumerate(top, start=1):
#         title = paper.get("title", "No Title")
#         authors = paper.get("authors", [])
#         if isinstance(authors, list):
#             authors = ", ".join(authors)

#         # ✅ Option B: use chunk_text if present, else text, else title
#         content = paper.get("chunk_text") or paper.get("text") or paper.get("title") or ""
#         if not content.strip():
#             continue

#         block = f"[{rank}] Title: {title}\nAuthors: {authors}\nContent: {content}\n"

#         if total_chars + len(block) > MAX_CONTEXT_CHARS:
#             break

#         context_chunks.append(block)
#         total_chars += len(block)

#         sources.append({
#             "title": title,
#             "authors": authors,
#             "index": idx,
#             "score": float(sim)
#         })

#     if not context_chunks:
#         return "No relevant documents found in the dataset.", []

#     context = "\n\n".join(context_chunks)

#     # Debug print to verify context
#     print("\n=== DEBUG CONTEXT PASSED TO LLM ===\n")
#     print(context[:1000])  # print first 1000 chars for inspection
#     print("\n==================================\n")

#     # 5) Prepare messages
#     system_msg = {
#         "role": "system",
#         "content": (
#             "You are a highly reliable research assistant. Use ONLY the provided CONTEXT. "
#             "If something is not in the context, say 'I cannot find it in the provided documents.' "
#             "Cite sources using [1], [2], ... based on context ordering."
#         )
#     }

#     messages = [system_msg]

#     if chat_history:
#         messages.extend(chat_history)

#     messages.append({
#         "role": "user",
#         "content": (
#             f"CONTEXT:\n{context}\n\n"
#             f"QUESTION: {query}\n\n"
#             "Answer using ONLY the context, with citations like [1], [2], etc."
#         )
#     })

#     # 6) LLM Call
#     try:
#         resp = client.chat.completions.create(
#             model=DEPLOYMENT_NAME,
#             temperature=0.0,
#             messages=messages,
#             max_tokens=800
#         )
#         answer = resp.choices[0].message.content.strip()
#     except Exception as e:
#         return f"❌ Error calling EPAM DIAL API: {e}", sources

#     return answer, sources

# # =======================
# # CLI Test
# # =======================
# if __name__ == "__main__":
#     q = "How can holonomic quantum gates be improved under environmental noise?"
#     ans, src = search_and_answer(q)
#     print("\n=== ANSWER ===\n")
#     print(ans)
#     print("\n=== SOURCES ===\n")
#     for s in src:
#         print(s)


# import os
# import json
# import faiss
# import numpy as np
# from openai import AzureOpenAI

# # =======================
# # CONFIG
# # =======================
# DIAL_API_KEY = "dial-8cgs24mz11f17skiwogufit8zum"
# AZURE_ENDPOINT = "https://ai-proxy.lab.epam.com"

# DEPLOYMENT_NAME = "gpt-4o-mini-2024-07-18"     # Chat LLM
# EMBEDDING_MODEL = "text-embedding-3-small-1"   # Embedding model

# FAISS_INDEX_PATH = "vector_store/faiss_index.bin"
# METADATA_PATH = "vector_store/metadata.json"
# EMBEDDINGS_JSON = "embeddings/paper_embeddings.json"  # ✅ Use the same file used to build the index

# FAISS_TOP_K = 50
# RERANK_TOP_K = 5
# MAX_CONTEXT_CHARS = 3500   # context size limit

# client = AzureOpenAI(
#     api_key=DIAL_API_KEY,
#     api_version="2024-02-01",
#     azure_endpoint=AZURE_ENDPOINT
# )

# # =======================
# # UTILITIES
# # =======================
# def load_faiss_index():
#     if not os.path.exists(FAISS_INDEX_PATH):
#         raise FileNotFoundError("❌ FAISS index missing! Run build_faiss_index.py first.")
#     index = faiss.read_index(FAISS_INDEX_PATH)
#     if index.ntotal == 0:
#         raise ValueError("❌ FAISS index is empty. Build the index with embeddings before querying.")
#     return index


# def load_embeddings_list():
#     if not os.path.exists(EMBEDDINGS_JSON):
#         raise FileNotFoundError("❌ embeddings JSON missing! Run generate_embeddings.py first.")
#     with open(EMBEDDINGS_JSON, "r", encoding="utf-8") as f:
#         return json.load(f)


# def load_metadata():
#     # Optional: load separate metadata if you prefer using lighter source info
#     if os.path.exists(METADATA_PATH):
#         with open(METADATA_PATH, "r", encoding="utf-8") as f:
#             return json.load(f)
#     return None


# def embed_text(text):
#     """Embed text using EPAM DIAL embeddings via AzureOpenAI client."""
#     resp = client.embeddings.create(model=EMBEDDING_MODEL, input=text)
#     emb = np.array(resp.data[0].embedding, dtype=np.float32)
#     return emb


# def cosine_sim(a, b):
#     if a is None or b is None:
#         return -1.0
#     na = np.linalg.norm(a)
#     nb = np.linalg.norm(b)
#     if na == 0 or nb == 0:
#         return -1.0
#     return float(np.dot(a, b) / (na * nb))

# # =======================
# # CORE RAG FUNCTION
# # =======================
# def search_and_answer(query, chat_history=None, faiss_top_k=FAISS_TOP_K, rerank_k=RERANK_TOP_K):

#     if not query or not query.strip():
#         return "Please enter a valid question.", []

#     print("🔍 Embedding query and retrieving context...")

#     index = load_faiss_index()
#     papers = load_embeddings_list()
#     metadata_map = load_metadata()  # dict keyed by index (string keys), or None

#     # 1) Embed query
#     q_vec = embed_text(query)
#     if q_vec.ndim == 1:
#         q_vec = np.expand_dims(q_vec, axis=0)

#     # Sanity check: query dimension vs index dimension
#     d_query = q_vec.shape[1]
#     d_index = index.d
#     if d_query != d_index:
#         return f"❌ Embedding dimension mismatch (query {d_query} vs index {d_index}). Check EMBEDDING_MODEL.", []

#     # 2) FAISS ANN search
#     k = max(1, min(faiss_top_k, index.ntotal))
#     distances, indices = index.search(q_vec, k)
#     distances = distances[0]
#     indices = indices[0]

#     # 3) Re-rank using cosine similarity against stored embeddings
#     candidates = []
#     for idx in indices:
#         if idx < 0 or idx >= len(papers):
#             continue
#         paper = papers[idx]
#         emb = np.array(paper["embedding"], dtype=np.float32)
#         sim = cosine_sim(q_vec.flatten(), emb)
#         candidates.append((idx, sim, paper))

#     candidates.sort(key=lambda x: x[1], reverse=True)
#     top = candidates[:max(1, rerank_k)]

#     if not top:
#         return "No relevant documents found in the dataset.", []

#     # 4) Context building
#     context_chunks = []
#     sources = []
#     total_chars = 0

#     for rank, (idx, sim, paper) in enumerate(top, start=1):
#         # Prefer metadata.json if present (lighter), else fall back to paper object
#         if metadata_map and str(idx) in metadata_map:
#             meta = metadata_map[str(idx)]
#             title = meta.get("title", paper.get("title", "No Title"))
#             authors = meta.get("authors", paper.get("authors", ""))
#             categories = meta.get("categories", paper.get("categories", ""))
#         else:
#             title = paper.get("title", "No Title")
#             authors = paper.get("authors", "")
#             categories = paper.get("categories", "")

#         # Normalize authors to string
#         if isinstance(authors, list):
#             authors = ", ".join(authors)

#         # Use chunk_text if present (best), else text/abstract/title fallback
#         content = (
#             paper.get("chunk_text")
#             or paper.get("text")
#             or paper.get("abstract")
#             or paper.get("title")
#             or ""
#         ).strip()
#         if not content:
#             # If no content stored in embeddings JSON, create a minimal block from metadata
#             content = f"Title: {title}. Categories: {categories}."

#         block = f"[{rank}] Title: {title}\nAuthors: {authors}\nCategories: {categories}\nContent: {content}\n"

#         if total_chars + len(block) > MAX_CONTEXT_CHARS:
#             break

#         context_chunks.append(block)
#         total_chars += len(block)

#         sources.append({
#             "title": title,
#             "authors": authors,
#             "index": idx,
#             "score": float(sim)
#         })

#     if not context_chunks:
#         return "No relevant documents found in the dataset.", []

#     context = "\n\n".join(context_chunks)

#     # Debug print to verify context
#     print("\n=== DEBUG CONTEXT PASSED TO LLM ===\n")
#     print(context[:1000])
#     print("\n==================================\n")

#     # 5) Prepare messages
#     system_msg = {
#         "role": "system",
#         "content": (
#             "You are a highly reliable research assistant. Use ONLY the provided CONTEXT. "
#             "If something is not in the context, say 'I cannot find it in the provided documents.' "
#             "Cite sources using [1], [2], ... based on context ordering."
#         )
#     }

#     messages = [system_msg]

#     if chat_history:
#         messages.extend(chat_history)

#     messages.append({
#         "role": "user",
#         "content": (
#             f"CONTEXT:\n{context}\n\n"
#             f"QUESTION: {query}\n\n"
#             "Answer using ONLY the context, with citations like [1], [2], etc."
#         )
#     })

#     # 6) LLM Call
#     try:
#         resp = client.chat.completions.create(
#             model=DEPLOYMENT_NAME,
#             temperature=0.0,
#             messages=messages,
#             max_tokens=800
#         )
#         answer = resp.choices[0].message.content.strip()
#     except Exception as e:
#         return f"❌ Error calling EPAM DIAL API: {e}", sources

#     return answer, sources

# # =======================
# # CLI Test
# # =======================
# if __name__ == "__main__":
#     q = "Which papers discuss prompt diphoton production at Tevatron/LHC energies?"
#     ans, src = search_and_answer(q)
#     print("\n=== ANSWER ===\n")
#     print(ans)
#     print("\n=== SOURCES ===\n")
#     for s in src:
#         print(s)









# import os
# import json
# import faiss
# import numpy as np
# from openai import AzureOpenAI

# # =======================
# # CONFIG
# # =======================
# DIAL_API_KEY = "dial-8cgs24mz11f17skiwogufit8zum"
# AZURE_ENDPOINT = "https://ai-proxy.lab.epam.com"

# DEPLOYMENT_NAME = "gpt-4o-mini-2024-07-18"
# EMBEDDING_MODEL = "text-embedding-3-small-1"

# FAISS_INDEX_PATH = "vector_store/faiss_index.bin"
# METADATA_PATH = "vector_store/metadata.json"
# EMBEDDINGS_JSON = "embeddings/paper_embeddings.json"

# FAISS_TOP_K = 50
# RERANK_TOP_K = 5
# MAX_CONTEXT_CHARS = 3500

# client = AzureOpenAI(
#     api_key=DIAL_API_KEY,
#     api_version="2024-02-01",
#     azure_endpoint=AZURE_ENDPOINT
# )

# # =======================
# # UTILITIES
# # =======================
# def load_faiss_index():
#     if not os.path.exists(FAISS_INDEX_PATH):
#         raise FileNotFoundError("❌ FAISS index missing! Run build_faiss_index.py first.")
#     index = faiss.read_index(FAISS_INDEX_PATH)
#     if index.ntotal == 0:
#         raise ValueError("❌ FAISS index is empty. Build the index with embeddings before querying.")
#     return index

# def load_embeddings_list():
#     if not os.path.exists(EMBEDDINGS_JSON):
#         raise FileNotFoundError("❌ embeddings JSON missing! Run generate_embeddings.py first.")
#     with open(EMBEDDINGS_JSON, "r", encoding="utf-8") as f:
#         return json.load(f)

# def load_metadata():
#     if os.path.exists(METADATA_PATH):
#         with open(METADATA_PATH, "r", encoding="utf-8") as f:
#             return json.load(f)
#     return None

# def embed_text(text):
#     resp = client.embeddings.create(model=EMBEDDING_MODEL, input=text)
#     emb = np.array(resp.data[0].embedding, dtype=np.float32)
#     return emb

# def cosine_sim(a, b):
#     if a is None or b is None:
#         return -1.0
#     na = np.linalg.norm(a)
#     nb = np.linalg.norm(b)
#     if na == 0 or nb == 0:
#         return -1.0
#     return float(np.dot(a, b) / (na * nb))

# # =======================
# # CORE RAG FUNCTION
# # =======================
# def search_and_answer(query, chat_history=None, faiss_top_k=FAISS_TOP_K, rerank_k=RERANK_TOP_K,
#                       author=None, category=None, year=None):

#     if not query or not query.strip():
#         return "Please enter a valid question.", []

#     print("🔍 Embedding query and retrieving context...")

#     index = load_faiss_index()
#     papers = load_embeddings_list()
#     metadata_map = load_metadata()

#     q_vec = embed_text(query)
#     if q_vec.ndim == 1:
#         q_vec = np.expand_dims(q_vec, axis=0)

#     d_query = q_vec.shape[1]
#     d_index = index.d
#     if d_query != d_index:
#         return f"❌ Embedding dimension mismatch (query {d_query} vs index {d_index}). Check EMBEDDING_MODEL.", []

#     k = max(1, min(faiss_top_k, index.ntotal))
#     distances, indices = index.search(q_vec, k)
#     distances = distances[0]
#     indices = indices[0]

#     candidates = []
#     for idx in indices:
#         if idx < 0 or idx >= len(papers):
#             continue
#         paper = papers[idx]
#         emb = np.array(paper["embedding"], dtype=np.float32)
#         sim = cosine_sim(q_vec.flatten(), emb)
#         candidates.append((idx, sim, paper))

#     candidates.sort(key=lambda x: x[1], reverse=True)
#     top = candidates[:max(1, rerank_k)]

#     if not top:
#         return "No relevant documents found in the dataset.", []

#     context_chunks = []
#     sources = []
#     total_chars = 0

#     for rank, (idx, sim, paper) in enumerate(top, start=1):
#         if metadata_map and str(idx) in metadata_map:
#             meta = metadata_map[str(idx)]
#             title = meta.get("title", paper.get("title", "No Title"))
#             authors = meta.get("authors", paper.get("authors", ""))
#             categories = meta.get("categories", paper.get("categories", ""))
#         else:
#             title = paper.get("title", "No Title")
#             authors = paper.get("authors", "")
#             categories = paper.get("categories", "")

#         if isinstance(authors, list):
#             authors = ", ".join(authors)

#         content = (
#             paper.get("chunk_text")
#             or paper.get("text")
#             or paper.get("abstract")
#             or paper.get("title")
#             or ""
#         ).strip()
#         if not content:
#             content = f"Title: {title}. Categories: {categories}."

#         block = f"[{rank}] Title: {title}\nAuthors: {authors}\nCategories: {categories}\nContent: {content}\n"

#         if total_chars + len(block) > MAX_CONTEXT_CHARS:
#             break

#         context_chunks.append(block)
#         total_chars += len(block)

#         sources.append({
#             "title": title,
#             "authors": authors,
#             "categories": categories,
#             "index": idx,
#             "score": float(sim)
#         })

#     if not context_chunks:
#         return "No relevant documents found in the dataset.", []

#     context = "\n\n".join(context_chunks)

#     print("\n=== DEBUG CONTEXT PASSED TO LLM ===\n")
#     print(context[:1000])
#     print("\n==================================\n")

#     system_msg = {
#         "role": "system",
#         "content": (
#             "You are a highly reliable research assistant. Use ONLY the provided CONTEXT. "
#             "If something is not in the context, say 'I cannot find it in the provided documents.' "
#             "Cite sources using [1], [2], ... based on context ordering."
#         )
#     }

#     messages = [system_msg]
#     if chat_history:
#         messages.extend(chat_history)

#     messages.append({
#         "role": "user",
#         "content": (
#             f"CONTEXT:\n{context}\n\n"
#             f"QUESTION: {query}\n\n"
#             "Answer using ONLY the context, with citations like [1], [2], etc."
#         )
#     })

#     try:
#         resp = client.chat.completions.create(
#             model=DEPLOYMENT_NAME,
#             temperature=0.0,
#             messages=messages,
#             max_tokens=800
#         )
#         answer = resp.choices[0].message.content.strip()
#     except Exception as e:
#         return f"❌ Error calling EPAM DIAL API: {e}", sources

#     # Apply filters
#     if author:
#         sources = [s for s in sources if author.lower() in s.get("authors", "").lower()]
#     if category:
#         sources = [s for s in sources if category.lower() in s.get("categories", "").lower() or category.lower() in s.get("title", "").lower()]
#     if year:
#         sources = [s for s in sources if str(year) in s.get("title", "") or str(year) in s.get("categories", "")]

#     return answer, sources

# # =======================
# # CLI Test
# # =======================
# if __name__ == "__main__":
#     q = "Which papers discuss prompt diphoton production at Tevatron/LHC energies?"
#     ans, src = search_and_answer(q)
#     print("\n=== ANSWER ===\n")
#     print(ans)
#     print("\n=== SOURCES ===\n")
#     for s in src:
#         print(s)




# import os
# import json
# import faiss
# import numpy as np
# from openai import AzureOpenAI

# # =======================
# # CONFIG
# # =======================
# DIAL_API_KEY = "dial-8cgs24mz11f17skiwogufit8zum"
# AZURE_ENDPOINT = "https://ai-proxy.lab.epam.com"

# DEPLOYMENT_NAME = "gpt-4o-mini-2024-07-18"
# EMBEDDING_MODEL = "text-embedding-3-small-1"

# FAISS_INDEX_PATH = "vector_store/faiss_index.bin"
# METADATA_PATH = "vector_store/metadata.json"
# EMBEDDINGS_JSON = "embeddings/paper_embeddings.json"

# FAISS_TOP_K = 50       # how many candidates to pull from FAISS
# RERANK_TOP_K = 5       # how many to keep after cosine re-ranking
# MAX_CONTEXT_CHARS = 3500

# # Shared AzureOpenAI client
# client = AzureOpenAI(
#     api_key=DIAL_API_KEY,
#     api_version="2024-02-01",
#     azure_endpoint=AZURE_ENDPOINT,
# )


# # =======================
# # UTILITIES
# # =======================
# def load_faiss_index():
#     """Load a pre-built FAISS index from disk."""
#     if not os.path.exists(FAISS_INDEX_PATH):
#         raise FileNotFoundError("❌ FAISS index missing! Run build_faiss_index.py first.")
#     index = faiss.read_index(FAISS_INDEX_PATH)
#     if index.ntotal == 0:
#         raise ValueError("❌ FAISS index is empty. Build the index with embeddings before querying.")
#     return index


# def load_embeddings_list():
#     """Load the embeddings + paper chunks from JSON."""
#     if not os.path.exists(EMBEDDINGS_JSON):
#         raise FileNotFoundError("❌ embeddings JSON missing! Run generate_embeddings.py first.")
#     with open(EMBEDDINGS_JSON, "r", encoding="utf-8") as f:
#         return json.load(f)


# def load_metadata():
#     """Load optional metadata mapping (index -> {title, authors, categories, ...})."""
#     if os.path.exists(METADATA_PATH):
#         with open(METADATA_PATH, "r", encoding="utf-8") as f:
#             return json.load(f)
#     return None


# def embed_text(text: str) -> np.ndarray:
#     """Create an embedding vector for a given text using the AzureOpenAI embedding model."""
#     resp = client.embeddings.create(model=EMBEDDING_MODEL, input=text)
#     emb = np.array(resp.data[0].embedding, dtype=np.float32)
#     return emb


# def cosine_sim(a: np.ndarray, b: np.ndarray) -> float:
#     """Cosine similarity between 2 vectors. Returns -1.0 if invalid/zero."""
#     if a is None or b is None:
#         return -1.0
#     na = np.linalg.norm(a)
#     nb = np.linalg.norm(b)
#     if na == 0 or nb == 0:
#         return -1.0
#     return float(np.dot(a, b) / (na * nb))


# # =======================
# # CORE RAG FUNCTION
# # =======================
# def search_and_answer(
#     query: str,
#     chat_history=None,
#     faiss_top_k: int = FAISS_TOP_K,
#     rerank_k: int = RERANK_TOP_K,
#     author: str = None,
#     category: str = None,
#     year: str = None,
# ):
#     """
#     Main RAG pipeline:
#       1. Embed the query
#       2. Search FAISS for nearest neighbors
#       3. Re-rank candidates with cosine similarity
#       4. Build context string from top chunks
#       5. Call AzureOpenAI (Dial) with context
#       6. Return (answer, sources)

#     Returns:
#         answer (str),
#         sources (list[dict]) where each dict has:
#           { "title", "authors", "categories", "index", "score" }
#     """
#     if not query or not query.strip():
#         return "Please enter a valid question.", []

#     print("🔍 Embedding query and retrieving context...")

#     # Load index + data
#     index = load_faiss_index()
#     papers = load_embeddings_list()
#     metadata_map = load_metadata()

#     # 1) Embed query
#     q_vec = embed_text(query)
#     if q_vec.ndim == 1:
#         q_vec = np.expand_dims(q_vec, axis=0)

#     d_query = q_vec.shape[1]
#     d_index = index.d
#     if d_query != d_index:
#         return (
#             f"❌ Embedding dimension mismatch (query {d_query} vs index {d_index}). "
#             f"Check EMBEDDING_MODEL.",
#             [],
#         )

#     # 2) FAISS search
#     k = max(1, min(faiss_top_k, index.ntotal))
#     distances, indices = index.search(q_vec, k)
#     distances = distances[0]
#     indices = indices[0]

#     # 3) Re-rank using cosine similarity between query and stored embeddings
#     candidates = []
#     for idx in indices:
#         if idx < 0 or idx >= len(papers):
#             continue
#         paper = papers[idx]
#         emb = np.array(paper["embedding"], dtype=np.float32)
#         sim = cosine_sim(q_vec.flatten(), emb)
#         candidates.append((idx, sim, paper))

#     candidates.sort(key=lambda x: x[1], reverse=True)
#     top = candidates[: max(1, rerank_k)]

#     if not top:
#         return "No relevant documents found in the dataset.", []

#     # 4) Build context + sources list
#     context_chunks = []
#     sources = []
#     total_chars = 0

#     for rank, (idx, sim, paper) in enumerate(top, start=1):
#         # metadata override if present
#         if metadata_map and str(idx) in metadata_map:
#             meta = metadata_map[str(idx)]
#             title = meta.get("title", paper.get("title", "No Title"))
#             authors = meta.get("authors", paper.get("authors", ""))
#             categories = meta.get("categories", paper.get("categories", ""))
#         else:
#             title = paper.get("title", "No Title")
#             authors = paper.get("authors", "")
#             categories = paper.get("categories", "")

#         if isinstance(authors, list):
#             authors = ", ".join(authors)

#         content = (
#             paper.get("chunk_text")
#             or paper.get("text")
#             or paper.get("abstract")
#             or paper.get("title")
#             or ""
#         ).strip()

#         if not content:
#             content = f"Title: {title}. Categories: {categories}."

#         block = (
#             f"[{rank}] Title: {title}\n"
#             f"Authors: {authors}\n"
#             f"Categories: {categories}\n"
#             f"Content: {content}\n"
#         )

#         # Respect max context size
#         if total_chars + len(block) > MAX_CONTEXT_CHARS:
#             break

#         context_chunks.append(block)
#         total_chars += len(block)

#         sources.append(
#             {
#                 "title": title,
#                 "authors": authors,
#                 "categories": categories,
#                 "index": idx,
#                 "score": float(sim),
#             }
#         )

#     if not context_chunks:
#         return "No relevant documents found in the dataset.", []

#     context = "\n\n".join(context_chunks)

#     print("\n=== DEBUG CONTEXT PASSED TO LLM ===\n")
#     print(context[:1000])
#     print("\n==================================\n")

#     # 5) Build messages for the LLM
#     system_msg = {
#         "role": "system",
#         "content": (
#             "You are a highly reliable research assistant. Use ONLY the provided CONTEXT. "
#             "If something is not in the context, say 'I cannot find it in the provided documents.' "
#             "Cite sources using [1], [2], ... based on context ordering."
#         ),
#     }

#     messages = [system_msg]
#     if chat_history:
#         # chat_history should be a list of {"role": "user"/"assistant", "content": "..."}
#         messages.extend(chat_history)

#     messages.append(
#         {
#             "role": "user",
#             "content": (
#                 f"CONTEXT:\n{context}\n\n"
#                 f"QUESTION: {query}\n\n"
#                 "Answer using ONLY the context, with citations like [1], [2], etc."
#             ),
#         }
#     )

#     # 6) Call AzureOpenAI (Dial)
#     try:
#         resp = client.chat.completions.create(
#             model=DEPLOYMENT_NAME,
#             temperature=0.0,
#             messages=messages,
#             max_tokens=800,
#         )
#         answer = resp.choices[0].message.content.strip()
#     except Exception as e:
#         return f"❌ Error calling EPAM DIAL API: {e}", sources

#     # 7) Apply optional filters on sources (answer itself is still based on all top chunks)
#     if author:
#         sources = [
#             s
#             for s in sources
#             if author.lower() in s.get("authors", "").lower()
#         ]
#     if category:
#         category_lower = category.lower()
#         sources = [
#             s
#             for s in sources
#             if category_lower in s.get("categories", "").lower()
#             or category_lower in s.get("title", "").lower()
#         ]
#     if year:
#         year_str = str(year)
#         sources = [
#             s
#             for s in sources
#             if year_str in s.get("title", "") or year_str in s.get("categories", "")
#         ]

#     return answer, sources


# # =======================
# # CLI Test
# # =======================
# if __name__ == "__main__":
#     q = "Which papers discuss prompt diphoton production at Tevatron/LHC energies?"
#     ans, src = search_and_answer(q)
#     print("\n=== ANSWER ===\n")
#     print(ans)
#     print("\n=== SOURCES ===\n")
#     for s in src:
#         print(s)







import os
import json
import faiss
import numpy as np
from openai import AzureOpenAI
from dotenv import load_dotenv  # NEW

# Load environment variables from .env (if present)
load_dotenv()

# =======================
# CONFIG
# =======================

# Secrets / environment-driven config
DIAL_API_KEY = os.getenv("DIAL_API_KEY")
AZURE_ENDPOINT = os.getenv("AZURE_ENDPOINT")
DIAL_API_VERSION = os.getenv("DIAL_API_VERSION", "2024-02-01")

if not DIAL_API_KEY or not AZURE_ENDPOINT:
    raise RuntimeError(
        "DIAL_API_KEY or AZURE_ENDPOINT not set. "
        "Make sure they are defined in your environment or in the .env file."
    )

# Model + RAG configuration (can also be moved to env later if needed)
DEPLOYMENT_NAME = os.getenv("DEPLOYMENT_NAME", "gpt-4o-mini-2024-07-18")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small-1")

FAISS_INDEX_PATH = os.getenv("FAISS_INDEX_PATH", "vector_store/faiss_index.bin")
METADATA_PATH = os.getenv("METADATA_PATH", "vector_store/metadata.json")
EMBEDDINGS_JSON = os.getenv("EMBEDDINGS_JSON", "embeddings/paper_embeddings.json")

FAISS_TOP_K = int(os.getenv("FAISS_TOP_K", "50"))       # how many candidates to pull from FAISS
RERANK_TOP_K = int(os.getenv("RERANK_TOP_K", "5"))      # how many to keep after cosine re-ranking
MAX_CONTEXT_CHARS = int(os.getenv("MAX_CONTEXT_CHARS", "3500"))

# Shared AzureOpenAI client
client = AzureOpenAI(
    api_key=DIAL_API_KEY,
    api_version=DIAL_API_VERSION,
    azure_endpoint=AZURE_ENDPOINT,
)

# =======================
# UTILITIES
# =======================
def load_faiss_index():
    """Load a pre-built FAISS index from disk."""
    if not os.path.exists(FAISS_INDEX_PATH):
        raise FileNotFoundError("❌ FAISS index missing! Run build_faiss_index.py first.")
    index = faiss.read_index(FAISS_INDEX_PATH)
    if index.ntotal == 0:
        raise ValueError("❌ FAISS index is empty. Build the index with embeddings before querying.")
    return index


def load_embeddings_list():
    """Load the embeddings + paper chunks from JSON."""
    if not os.path.exists(EMBEDDINGS_JSON):
        raise FileNotFoundError("❌ embeddings JSON missing! Run generate_embeddings.py first.")
    with open(EMBEDDINGS_JSON, "r", encoding="utf-8") as f:
        return json.load(f)


def load_metadata():
    """Load optional metadata mapping (index -> {title, authors, categories, ...})."""
    if os.path.exists(METADATA_PATH):
        with open(METADATA_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return None


def embed_text(text: str) -> np.ndarray:
    """Create an embedding vector for a given text using the AzureOpenAI embedding model."""
    resp = client.embeddings.create(model=EMBEDDING_MODEL, input=text)
    emb = np.array(resp.data[0].embedding, dtype=np.float32)
    return emb


def cosine_sim(a: np.ndarray, b: np.ndarray) -> float:
    """Cosine similarity between 2 vectors. Returns -1.0 if invalid/zero."""
    if a is None or b is None:
        return -1.0
    na = np.linalg.norm(a)
    nb = np.linalg.norm(b)
    if na == 0 or nb == 0:
        return -1.0
    return float(np.dot(a, b) / (na * nb))


# =======================
# CORE RAG FUNCTION
# =======================
def search_and_answer(
    query: str,
    chat_history=None,
    faiss_top_k: int = FAISS_TOP_K,
    rerank_k: int = RERANK_TOP_K,
    author: str = None,
    category: str = None,
    year: str = None,
):
    """
    Main RAG pipeline:
      1. Embed the query
      2. Search FAISS for nearest neighbors
      3. Re-rank candidates with cosine similarity
      4. Build context string from top chunks
      5. Call AzureOpenAI (Dial) with context
      6. Return (answer, sources)

    Returns:
        answer (str),
        sources (list[dict]) where each dict has:
          { "title", "authors", "categories", "index", "score" }
    """
    if not query or not query.strip():
        return "Please enter a valid question.", []

    print("🔍 Embedding query and retrieving context...")

    # Load index + data
    index = load_faiss_index()
    papers = load_embeddings_list()
    metadata_map = load_metadata()

    # 1) Embed query
    q_vec = embed_text(query)
    if q_vec.ndim == 1:
        q_vec = np.expand_dims(q_vec, axis=0)

    d_query = q_vec.shape[1]
    d_index = index.d
    if d_query != d_index:
        return (
            f"❌ Embedding dimension mismatch (query {d_query} vs index {d_index}). "
            f"Check EMBEDDING_MODEL.",
            [],
        )

    # 2) FAISS search
    k = max(1, min(faiss_top_k, index.ntotal))
    distances, indices = index.search(q_vec, k)
    distances = distances[0]
    indices = indices[0]

    # 3) Re-rank using cosine similarity between query and stored embeddings
    candidates = []
    for idx in indices:
        if idx < 0 or idx >= len(papers):
            continue
        paper = papers[idx]
        emb = np.array(paper["embedding"], dtype=np.float32)
        sim = cosine_sim(q_vec.flatten(), emb)
        candidates.append((idx, sim, paper))

    candidates.sort(key=lambda x: x[1], reverse=True)
    top = candidates[: max(1, rerank_k)]

    if not top:
        return "No relevant documents found in the dataset.", []

    # 4) Build context + sources list
    context_chunks = []
    sources = []
    total_chars = 0

    for rank, (idx, sim, paper) in enumerate(top, start=1):
        # metadata override if present
        if metadata_map and str(idx) in metadata_map:
            meta = metadata_map[str(idx)]
            title = meta.get("title", paper.get("title", "No Title"))
            authors = meta.get("authors", paper.get("authors", ""))
            categories = meta.get("categories", paper.get("categories", ""))
        else:
            title = paper.get("title", "No Title")
            authors = paper.get("authors", "")
            categories = paper.get("categories", "")

        if isinstance(authors, list):
            authors = ", ".join(authors)

        content = (
            paper.get("chunk_text")
            or paper.get("text")
            or paper.get("abstract")
            or paper.get("title")
            or ""
        ).strip()

        if not content:
            content = f"Title: {title}. Categories: {categories}."

        block = (
            f"[{rank}] Title: {title}\n"
            f"Authors: {authors}\n"
            f"Categories: {categories}\n"
            f"Content: {content}\n"
        )

        # Respect max context size
        if total_chars + len(block) > MAX_CONTEXT_CHARS:
            break

        context_chunks.append(block)
        total_chars += len(block)

        sources.append(
            {
                "title": title,
                "authors": authors,
                "categories": categories,
                "index": idx,
                "score": float(sim),
            }
        )

    if not context_chunks:
        return "No relevant documents found in the dataset.", []

    context = "\n\n".join(context_chunks)

    print("\n=== DEBUG CONTEXT PASSED TO LLM ===\n")
    print(context[:1000])
    print("\n==================================\n")

    # 5) Build messages for the LLM
    system_msg = {
        "role": "system",
        "content": (
            "You are a highly reliable research assistant. Use ONLY the provided CONTEXT. "
            "If something is not in the context, say 'I cannot find it in the provided documents.' "
            "Cite sources using [1], [2], ... based on context ordering."
        ),
    }

    messages = [system_msg]
    if chat_history:
        # chat_history should be a list of {"role": "user"/"assistant", "content": "..."}
        messages.extend(chat_history)

    messages.append(
        {
            "role": "user",
            "content": (
                f"CONTEXT:\n{context}\n\n"
                f"QUESTION: {query}\n\n"
                "Answer using ONLY the context, with citations like [1], [2], etc."
            ),
        }
    )

    # 6) Call AzureOpenAI (Dial)
    try:
        resp = client.chat.completions.create(
            model=DEPLOYMENT_NAME,
            temperature=0.0,
            messages=messages,
            max_tokens=800,
        )
        answer = resp.choices[0].message.content.strip()
    except Exception as e:
        return f"❌ Error calling EPAM DIAL API: {e}", sources

    # 7) Apply optional filters on sources (answer itself is still based on all top chunks)
    if author:
        sources = [
            s
            for s in sources
            if author.lower() in s.get("authors", "").lower()
        ]
    if category:
        category_lower = category.lower()
        sources = [
            s
            for s in sources
            if category_lower in s.get("categories", "").lower()
            or category_lower in s.get("title", "").lower()
        ]
    if year:
        year_str = str(year)
        sources = [
            s
            for s in sources
            if year_str in s.get("title", "") or year_str in s.get("categories", "")
        ]

    return answer, sources


# =======================
# CLI Test
# =======================
if __name__ == "__main__":
    q = "Which papers discuss prompt diphoton production at Tevatron/LHC energies?"
    ans, src = search_and_answer(q)
    print("\n=== ANSWER ===\n")
    print(ans)
    print("\n=== SOURCES ===\n")
    for s in src:
        print(s)
