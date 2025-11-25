# import os
# import requests
# import json
# from query_faiss import search_query  # Import your FAISS search function

# # ⚡ Step 1: Set your DIAL API key
# DIAL_API_KEY = "dial-8cgs24mz11f17skiwogufit8zum"
#   # <-- Replace with your actual key

# # ⚡ Step 2: Set the API endpoint
# DIAL_API_URL = "https://api.epam.com/dial/v1/generate"

# def generate_answer(query, top_k=5):
#     # Step 3: Retrieve top-k relevant chunks from FAISS
#     results = search_query(query, top_k=top_k)

#     # Step 4: Combine chunk texts into a single context string
#     context = ""
#     citations = []
#     for i, r in enumerate(results):
#         context += f"\nChunk {i+1}:\n{r['chunk_text']}\n"
#         citations.append(f"{r['title']} (Authors: {', '.join(r['authors'])})")

#     # Step 5: Prepare payload for Dial API
#     payload = {
#         "model": "gpt-4o-mini",
#         "input": f"Use the following context to answer the question:\n{context}\n\nQuestion: {query}\n\nInclude citations if relevant.",
#         "temperature": 0.2,
#         "max_output_tokens": 500
#     }

#     headers = {
#         "Content-Type": "application/json",
#         "Authorization": f"Bearer {DIAL_API_KEY}"
#     }

#     # Step 6: Send request to Dial API
#     response = requests.post(DIAL_API_URL, headers=headers, data=json.dumps(payload))

#     if response.status_code == 200:
#         answer = response.json().get("output_text", "")
#         return answer, citations
#     else:
#         print("Error:", response.status_code, response.text)
#         return None, citations

# # ⚡ Example usage
# if __name__ == "__main__":
#     user_query = "What are the latest developments in transformer architectures?"
#     answer, sources = generate_answer(user_query, top_k=3)
#     print("\n=== ANSWER ===\n")
#     print(answer)
#     print("\n=== SOURCES ===\n")
#     for s in sources:
#         print(s)



# import os
# import requests
# import json
# from query_faiss import search_query  # Import your FAISS search function

# # ⚡ Step 1: Set your DIAL API key
# DIAL_API_KEY = "dial-8cgs24mz11f17skiwogufit8zum"
# # <-- Replace with your actual key

# # ⚡ Step 2: Set the API endpoint
# DIAL_API_URL = "https://ai-proxy.lab.epam.com"

# def generate_answer(query, top_k=5):
#     # Step 3: Retrieve top-k relevant chunks from FAISS
#     results = search_query(query, top_k=top_k)

#     # Step 4: Combine chunk texts into a single context string
#     context = ""
#     citations = []
#     for i, r in enumerate(results):
#         context += f"\nChunk {i+1}:\n{r['chunk_text']}\n"

#         # Ensure authors is a list
#         authors = r['authors']
#         if isinstance(authors, str):
#             authors = [authors]
#         citations.append(f"{r['title']} (Authors: {', '.join(authors)})")

#     # Step 5: Prepare payload for Dial API (use 'prompt' instead of 'input')
#     payload = {
#         "model": "gpt-4o-mini",
#         "prompt": f"Use the following context to answer the question:\n{context}\n\nQuestion: {query}\n\nInclude citations if relevant.",
#         "temperature": 0.2,
#         "max_output_tokens": 500
#     }

#     headers = {
#         "Content-Type": "application/json",
#         "Authorization": f"Bearer {DIAL_API_KEY}"
#     }

#     # Step 6: Send request to Dial API
#     response = requests.post(DIAL_API_URL, headers=headers, data=json.dumps(payload))

#     if response.status_code == 200:
#         answer = response.json().get("output_text", "")
#         return answer, citations
#     else:
#         print("Error:", response.status_code, response.text)
#         return None, citations

# # ⚡ Example usage
# if __name__ == "__main__":
#     user_query = "What are the latest developments in transformer architectures?"
#     answer, sources = generate_answer(user_query, top_k=3)
#     print("\n=== ANSWER ===\n")
#     print(answer)
#     print("\n=== SOURCES ===\n")
#     for s in sources:
#         print(s)








# from openai import AzureOpenAI
# from query_faiss import search_query  # Your FAISS search function

# # ⚡ Step 1: Set your DIAL API Key here
# DIAL_API_KEY = "dial-8cgs24mz11f17skiwogufit8zum"

# # ⚡ Step 2: Connect to EPAM AI Proxy endpoint
# client = AzureOpenAI(
#     api_key=DIAL_API_KEY,
#     api_version="2024-02-01",
#     azure_endpoint="https://ai-proxy.lab.epam.com"
# )

# # ⚡ Step 3: Deployment name for GPT model
# deployment_name = "gpt-4o-mini-2024-07-18"  # Use the model your manager recommended

# def generate_answer(query, top_k=5):
#     results = search_query(query, top_k=top_k)
#     context = ""
#     citations = []
#     for i, r in enumerate(results):
#         context += f"\nChunk {i+1}:\n{r['chunk_text']}\n"
#         authors = r['authors']
#         if isinstance(authors, str):
#             authors = [authors]
#         citations.append(f"{r['title']} (Authors: {', '.join(authors)})")

#     response = client.chat.completions.create(
#         model=deployment_name,
#         temperature=0.2,
#         messages=[
#             {
#                 "role": "user",
#                 "content": f"Use the following context to answer the question:\n{context}\n\nQuestion: {query}\n\nInclude citations if relevant."
#             }
#         ],
#     )

#     # ⚡ Corrected attribute access
#     answer = response.choices[0].message.content
#     return answer, citations


# # ⚡ Example usage
# if __name__ == "__main__":
#     user_query = "What are the latest developments in transformer architectures?"
#     answer, sources = generate_answer(user_query, top_k=3)

#     print("\n=== ANSWER ===\n")
#     print(answer)
#     print("\n=== SOURCES ===\n")
#     for s in sources:
#         print(s)






# from openai import AzureOpenAI
# from query_faiss import search_query  # Your FAISS search function

# # ⚡ Step 1: Set your DIAL API Key here
# DIAL_API_KEY = "dial-8cgs24mz11f17skiwogufit8zum"

# # ⚡ Step 2: Connect to EPAM AI Proxy endpoint
# client = AzureOpenAI(
#     api_key=DIAL_API_KEY,
#     api_version="2024-02-01",
#     azure_endpoint="https://ai-proxy.lab.epam.com"
# )

# # ⚡ Step 3: Deployment name for GPT model
# deployment_name = "gpt-4o-mini-2024-07-18"  # Use the model your manager recommended

# # ⚡ Step 4: Max characters to include in context to avoid token issues
# MAX_CONTEXT_CHARS = 3000

# def generate_answer(query, top_k=5):
#     results = search_query(query, top_k=top_k)

#     if not results:
#         return "No relevant chunks found for this query.", []

#     # Combine chunk texts safely
#     context = ""
#     citations = []
#     for i, r in enumerate(results):
#         chunk_text = r.get('chunk_text', '')
#         if len(context) + len(chunk_text) > MAX_CONTEXT_CHARS:
#             break
#         context += f"\nChunk {i+1}:\n{chunk_text}\n"

#         authors = r.get('authors', [])
#         if isinstance(authors, str):
#             authors = [authors]
#         citations.append(f"{r.get('title','Unknown Title')} (Authors: {', '.join(authors)})")

#     response = client.chat.completions.create(
#         model=deployment_name,
#         temperature=0.2,
#         messages=[
#             {
#                 "role": "user",
#                 "content": f"Use the following context to answer the question:\n{context}\n\nQuestion: {query}\n\nInclude citations if relevant."
#             }
#         ],
#     )

#     # ⚡ Correct attribute access
#     answer = getattr(response.choices[0].message, "content", "")
#     return answer, citations


# # ⚡ Example usage
# if __name__ == "__main__":
#     user_query = "What are the latest developments in transformer architectures?"
#     answer, sources = generate_answer(user_query, top_k=3)

#     print("\n=== ANSWER ===\n")
#     print(answer)
#     print("\n=== SOURCES ===\n")
#     for s in sources:
#         print(s)






from openai import AzureOpenAI
from query_faiss import search_query  # Your FAISS search function

# ⚡ Step 1: Set your DIAL API Key here
DIAL_API_KEY = "dial-8cgs24mz11f17skiwogufit8zum"

# ⚡ Step 2: Connect to EPAM AI Proxy endpoint
client = AzureOpenAI(
    api_key=DIAL_API_KEY,
    api_version="2024-02-01",
    azure_endpoint="https://ai-proxy.lab.epam.com"
)

# ⚡ Step 3: Deployment name for GPT model
deployment_name = "gpt-4o-mini-2024-07-18"  # Use the model your manager recommended

def generate_answer(query, top_k=5):
    # Retrieve top-k relevant chunks from FAISS
    results = search_query(query, top_k=top_k)

    # Handle empty results
    if not results:
        return "No relevant documents found in the dataset.", []

    # Combine chunk texts into context
    context = ""
    citations = []
    for i, r in enumerate(results):
        context += f"\nChunk {i+1}:\n{r['chunk_text']}\n"
        authors = r['authors']
        if isinstance(authors, str):
            authors = [authors]
        citations.append(f"{r['title']} (Authors: {', '.join(authors)})")

    # ⚡ Strict context-only prompt
    prompt_text = (
        f"You are an AI assistant. Answer the question using ONLY the context provided below. "
        f"Do NOT include any information from your prior knowledge. "
        f"If the answer is not in the context, say you cannot find it.\n\n"
        f"CONTEXT:\n{context}\n\n"
        f"QUESTION: {query}\n\n"
        f"Include citations if relevant."
    )

    # Send request to DIAL API
    response = client.chat.completions.create(
        model=deployment_name,
        temperature=0.2,
        messages=[
            {"role": "user", "content": prompt_text}
        ],
    )

    # Correct attribute access
    answer = response.choices[0].message.content.strip()
    return answer, citations


# ⚡ Example usage
if __name__ == "__main__":
    user_query = "What are the latest developments in transformer architectures?"
    answer, sources = generate_answer(user_query, top_k=3)

    print("\n=== ANSWER ===\n")
    print(answer)
    print("\n=== SOURCES ===\n")
    for s in sources:
        print(s)
