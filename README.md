📘 Research-AI — RAG-powered Research Assistant

Research-AI is an end-to-end system for exploring research papers using:

Streamlit Frontend UI

FastAPI Backend API

Azure OpenAI (Dial) models

FAISS vector search + embeddings

RAG (Retrieval Augmented Generation)

The app allows users to:

✅ Ask research questions
✅ Retrieve relevant papers from FAISS
✅ Generate LLM-based answers grounded in context
✅ View similarity scores & paper metadata
✅ Summarize individual papers
✅ Maintain multi-turn conversation context

🏗️ Project Structure (current)
project/
│── app.py                   # Streamlit frontend
│── fastapi_app.py           # FastAPI backend
│── rag_query.py             # RAG pipeline (FAISS + Dial)
│── generate_embeddings.py   # Embedding generation
│── build_faiss_index.py     # FAISS index builder
│── data/                    # Raw + processed data (ignored by git)
│── embeddings/              # Embedding files (ignored by git)
│── vector_store/            # FAISS index + metadata (ignored)
│── .gitignore
│── requirements.txt

🚀 Tech Stack
Layer	Technology
Frontend	Streamlit UI
Backend API	FastAPI + Uvicorn
LLM	Azure OpenAI (Dial Gateway)
Embeddings	text-embedding-3-small-1
Vector Store	FAISS
Storage	JSON metadata + local index
🔧 Setup Instructions
1️⃣ Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows
# source venv/bin/activate  # macOS/Linux

2️⃣ Install dependencies
pip install -r requirements.txt

3️⃣ Create .env file (important)

Create a file named .env in the project root:

DIAL_API_KEY=your_key_here
AZURE_ENDPOINT=https://ai-proxy.lab.epam.com
DIAL_API_VERSION=2024-02-01


⚠️ .env is ignored by git.

▶️ How to Run the System
Start the FastAPI backend
uvicorn fastapi_app:app --reload


Available endpoints:

GET /health

POST /hello

POST /rag_query ← main RAG endpoint

Docs available at:

👉 http://127.0.0.1:8000/docs

👉 http://127.0.0.1:8000/redoc

Start the Streamlit frontend

In another terminal (same venv):

streamlit run app.py


This launches the UI that communicates with the FastAPI backend.

📦 Notes on Data / Indexes

These folders are not pushed to git:

data/

embeddings/

vector_store/

If you clone this project on a new machine, you must:

Re-download or place your dataset

Run generate_embeddings.py

Run build_faiss_index.py

 Features in the App

✔ Multi-turn chat with memory
✔ RAG grounding using FAISS
✔ Debug mode for inspecting context
✔ Filters: author / category / year
✔ Paper summarization
✔ Similarity score visualization
✔ Citation export tools

🛠️ Development Notes

Avoid hard-coded constants (we will move to .env later)

Add error handling in API layer

Refactor into /backend + /frontend structure (upcoming step)

Use Pydantic models for request/response validation