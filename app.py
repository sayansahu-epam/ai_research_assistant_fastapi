
# import matplotlib.pyplot as plt
# import streamlit as st
# import json
# from rag_query import search_and_answer

# def summarize_paper_by_title(title):
#     """Find chunks matching the selected title and summarize them using Dial API."""
#     try:
#         with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
#             papers = json.load(f)
#     except Exception as e:
#         return f"❌ Failed to load embeddings: {e}"

#     matching_chunks = [
#         p.get("chunk_text") or p.get("text") or p.get("abstract") or p.get("title")
#         for p in papers if p.get("title", "").strip() == title.strip()
#     ]
#     if not matching_chunks:
#         return "❌ No chunks found for the selected paper."

#     context = "\n\n".join(matching_chunks)
#     context = context[:3500]

#     from openai import AzureOpenAI
#     client = AzureOpenAI(
#         api_key="dial-8cgs24mz11f17skiwogufit8zum",
#         api_version="2024-02-01",
#         azure_endpoint="https://ai-proxy.lab.epam.com"
#     )

#     messages = [
#         {
#             "role": "system",
#             "content": "You are a research assistant. Summarize the following paper content clearly and concisely."
#         },
#         {
#             "role": "user",
#             "content": f"CONTENT:\n{context}\n\nPlease summarize this paper."
#         }
#     ]

#     try:
#         resp = client.chat.completions.create(
#             model="gpt-4o-mini-2024-07-18",
#             messages=messages,
#             temperature=0.3,
#             max_tokens=600
#         )
#         return resp.choices[0].message.content.strip()
#     except Exception as e:
#         return f"❌ Error during summarization: {e}"

# # =======================
# # Streamlit UI Setup (Styled)
# # =======================
# st.set_page_config(page_title="AI Research Assistant", layout="wide")

# st.markdown("""
#     <style>
#     /* Hide Streamlit default header */
#     header[data-testid="stHeader"] {
#         display: none;
#     }
#     </style>
# """, unsafe_allow_html=True)


# st.markdown("<div style='padding-top:140px;'>", unsafe_allow_html=True)




# # =======================
# # Sidebar: Chat History
# # =======================
# st.sidebar.markdown("""
#     <div style='margin-top:-20px; margin-bottom:10px;'>
#         <h1 style='font-size:28px; color:#004080; font-weight:bold;'>💬 Chat History</h1>
#     </div>
# """, unsafe_allow_html=True)




# if st.sidebar.button("🗑️ Clear Chat"):
#     st.session_state.chat_history = []
#     st.session_state.messages = []
#     st.session_state.last_sources = []
#     st.sidebar.success("Chat cleared.")


# if st.session_state.messages:
#     for i, msg in enumerate(st.session_state.messages, start=1):
#         query_preview = msg["query"][:40] + "..." if len(msg["query"]) > 40 else msg["query"]
#         with st.sidebar.expander(f"Q{i}: {query_preview}"):
#             st.markdown(msg["answer"])
# else:
#     st.sidebar.info("No chat history yet. Run a query to see it here.")



# st.markdown("""
#     <style>
#     body {
#         background-color: #e6f0ff !important;
#     }
#     </style>
# """, unsafe_allow_html=True)

# st.markdown("""
#     <style>
#     body {
#         background-color: #e6f0ff !important;
#     }
#     </style>
# """, unsafe_allow_html=True)

# st.markdown("""
#     <style>
#     html, body {
#         font-family: 'Segoe UI', sans-serif;
#         background-color: #e6f0ff;
#         color: #333;
#     }
#     .block-container {
#         padding: 2rem;
#         background-color: #e6f0ff;
#         border-radius: 10px;
#         box-shadow: 0 2px 10px rgba(0,0,0,0.05);
#     }
#     .stTextInput > div > input {
#         font-size: 16px;
#         padding: 0.6rem;
#         border-radius: 6px;
#         border: 1px solid #ccc;
#     }
#     .stButton > button {
#         background-color: #0066cc;
#         color: white;
#         font-weight: bold;
#         border-radius: 6px;
#         padding: 0.5rem 1.2rem;
#         border: none;
#     }
#     .stCheckbox > label {
#         font-size: 15px;
#     }
#     .stExpander > div > div {
#         background-color: #f9f9f9;
#         padding: 0.7rem;
#         border-radius: 6px;
#         border: 1px solid #ddd;
#     }
#     .stCaption {
#         font-size: 13px;
#         color: #666;
#     }
#     </style>
# """, unsafe_allow_html=True)

# # =======================
# # Sticky Header
# # =======================
# st.markdown("""
# <div style="position:fixed; top:0; left:0; right:0; margin-left:auto; margin-right:auto; max-width:85%; z-index:999; background: linear-gradient(to right, #0066cc, #3399ff); padding:10px 16px; border-radius:8px; box-shadow: 0 2px 6px rgba(0,0,0,0.1);">
#     <h2 style="color:white; text-align:center; margin:4px 0;">RESEARCH-AI</h2>
#     <p style="color:white; text-align:center; font-size:16px; margin:0;">Your AI-powered Research Companion</p>
# </div>
# """, unsafe_allow_html=True)

# #st.markdown("Ask any question/s you want to research about?")

# # =======================
# # Session state
# # =======================
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []
# if "last_sources" not in st.session_state:
#     st.session_state.last_sources = []
# if "messages" not in st.session_state:
#     st.session_state.messages = []

# # =======================
# # Controls
# # =======================
# col1, col2 = st.columns([3, 1])
# with col1:
#     query = st.text_input(
#         "🔍 Enter your research question:",
#         placeholder="e.g. How can holonomic quantum gates be improved under environmental noise?"
#     )
# with col2:
#     show_debug = st.checkbox("Show retrieved context", value=False)

# # Filters
# with st.expander("🔎 Filters"):
#     author_filter = st.text_input("Filter by author (optional):", placeholder="e.g. Koichi Fujii")
#     category_filter = st.text_input("Filter by category (optional):", placeholder="e.g. Quantum Physics")
#     year_filter = st.text_input("Filter by year (optional):", placeholder="e.g. 2021")

# # # History controls
# # hist_col1, hist_col2 = st.columns([1, 1])
# # with hist_col1:
# #     if st.button("Clear chat"):
# #         st.session_state.chat_history = []
# #         st.session_state.messages = []
# #         st.session_state.last_sources = []
# #         st.success("Chat cleared.")
# # with hist_col2:
# #     st.caption(f"Messages in chat: {len(st.session_state.messages)}")

# # =======================
# # Submit Button
# # =======================
# if st.button("Run RAG Query") and query.strip():
#     st.session_state.chat_history.append({"role": "user", "content": query})

#     with st.spinner("Retrieving context and generating answer..."):
#         answer, sources = search_and_answer(
#             query,
#             chat_history=st.session_state.chat_history,
#             author=author_filter.strip() if author_filter else None,
#             category=category_filter.strip() if category_filter else None,
#             year=year_filter.strip() if year_filter else None
#         )

#     st.session_state.chat_history.append({"role": "assistant", "content": answer})
#     st.session_state.last_sources = sources
#     st.session_state.messages.append({
#         "query": query,
#         "answer": answer,
#         "sources": sources
#     })

# # =======================
# # Display conversation
# # =======================
# if st.session_state.messages:
#     st.subheader("🧠 Conversation")
#     for i, msg in enumerate(st.session_state.messages, start=1):
#         st.markdown(f"**Q{i}:** {msg['query']}")
#         if "No relevant documents" in msg["answer"] or "I cannot find" in msg["answer"]:
#             st.warning("No relevant papers found for this query. Try rephrasing or asking about another topic.")
#         else:
#             st.markdown(msg["answer"])

#         sources = msg.get("sources", [])
#         if sources:
#             with st.expander(f"📚 Sources for Q{i}"):
#                 for j, src in enumerate(sources, start=1):
#                     st.markdown(f"**[{j}] {src['title']}**")
#                     st.markdown(f"- **Authors:** {src['authors']}")
#                     st.markdown(f"- **Similarity Score:** `{src['score']:.4f}`")
#                     st.markdown(f"- **Index in FAISS:** `{src['index']}`")

#                 # Citation export
#                 citation_texts = []
#                 for src in sources:
#                     title = src.get("title", "Untitled")
#                     authors_val = src.get("authors", [])
#                     authors = ", ".join(authors_val) if isinstance(authors_val, list) else str(authors_val)
#                     citation = f"{authors} (arXiv). {title}."
#                     citation_texts.append(citation)
#                 full_citation_block = "\n".join(citation_texts)
#                 st.text_area("📋 Exportable citations", value=full_citation_block, height=120)
#                 st.download_button(
#                     label="⬇️ Download citations",
#                     data=full_citation_block,
#                     file_name=f"citations_q{i}.txt",
#                     mime="text/plain",
#                     key=f"download_q{i}"
#                 )

#                 # =======================
#         # Visual Analytics: Score Distribution
#         # =======================
#         scores = [s["score"] for s in sources]
#         titles = [s["title"][:40] + "..." if len(s["title"]) > 40 else s["title"] for s in sources]

#         fig, ax = plt.subplots(figsize=(8, len(titles) * 0.6))  # wider and taller
#         ax.barh(titles, scores, color="skyblue")
#         ax.set_xlabel("Relevance Score")
#         ax.set_title("Score Distribution of Retrieved Papers")
#         ax.tick_params(axis='y', labelsize=10)
#         st.pyplot(fig)








#         if show_debug and sources:
#             st.markdown(f"**🧾 Retrieved Context for Q{i}**")
#             try:
#                 with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
#                     papers = json.load(f)
#                 context_blocks = []
#                 for k, src in enumerate(sources, start=1):
#                     idx = src["index"]
#                     if 0 <= idx < len(papers):
#                         paper = papers[idx]
#                         title = paper.get("title", "No Title")
#                         authors = paper.get("authors", "")
#                         content = paper.get("chunk_text") or paper.get("text") or paper.get("abstract") or ""
#                         block = f"[{k}] Title: {title}\nAuthors: {authors}\nContent: {content}\n"
#                         context_blocks.append(block)
#                 if context_blocks:
#                     st.text("\n\n".join(context_blocks[:3]))
#                 else:
#                     st.info("No context blocks available for these sources.")
#             except Exception as e:
#                 st.error(f"Could not load context: {e}")
# else:
#     st.info("Enter a question and click 'Run RAG Query' to begin. Your conversation will appear here as you ask questions.")

# # =======================
# # Summarization UI
# # =======================
# st.subheader(" Paper Summarization")

# summarize_toggle = st.checkbox("Summarize a specific paper")

# if summarize_toggle:
#     try:
#         with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
#             papers = json.load(f)
#         titles = [p.get("title", "No Title") for p in papers[:50]]
#         selected_title = st.selectbox("Select a paper to summarize:", titles)

#         if st.button("Summarize Paper"):
#             with st.spinner("Generating summary..."):
#                 summary = summarize_paper_by_title(selected_title)
#             st.markdown("### 📄 Summary")
#             st.markdown(summary)
#     except Exception as e:
#         st.error(f"Could not load papers for summarization: {e}")

# st.markdown("</div>", unsafe_allow_html=True)
# st.markdown("</div>", unsafe_allow_html=True)









# import matplotlib.pyplot as plt
# import streamlit as st
# import json
# from rag_query import search_and_answer

# def summarize_paper_by_title(title):
#     """Find chunks matching the selected title and summarize them using Dial API."""
#     try:
#         with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
#             papers = json.load(f)
#     except Exception as e:
#         return f"❌ Failed to load embeddings: {e}"

#     matching_chunks = [
#         p.get("chunk_text") or p.get("text") or p.get("abstract") or p.get("title")
#         for p in papers if p.get("title", "").strip() == title.strip()
#     ]
#     if not matching_chunks:
#         return "❌ No chunks found for the selected paper."

#     context = "\n\n".join(matching_chunks)
#     context = context[:3500]

#     from openai import AzureOpenAI
#     client = AzureOpenAI(
#         api_key="dial-8cgs24mz11f17skiwogufit8zum",
#         api_version="2024-02-01",
#         azure_endpoint="https://ai-proxy.lab.epam.com"
#     )

#     messages = [
#         {
#             "role": "system",
#             "content": "You are a research assistant. Summarize the following paper content clearly and concisely."
#         },
#         {
#             "role": "user",
#             "content": f"CONTENT:\n{context}\n\nPlease summarize this paper."
#         }
#     ]

#     try:
#         resp = client.chat.completions.create(
#             model="gpt-4o-mini-2024-07-18",
#             messages=messages,
#             temperature=0.3,
#             max_tokens=600
#         )
#         return resp.choices[0].message.content.strip()
#     except Exception as e:
#         return f"❌ Error during summarization: {e}"

# # =======================
# # Streamlit UI Setup (Styled)
# # =======================
# st.set_page_config(page_title="AI Research Assistant", layout="wide")

# st.markdown("""
#     <style>
#     /* Hide Streamlit default header */
#     header[data-testid="stHeader"] {
#         display: none;
#     }
#     </style>
# """, unsafe_allow_html=True)

# st.markdown("<div style='padding-top:140px;'>", unsafe_allow_html=True)

# # =======================
# # Session state (MOVED UP TO AVOID ATTRIBUTE ERROR)
# # =======================
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []
# if "last_sources" not in st.session_state:
#     st.session_state.last_sources = []
# if "messages" not in st.session_state:
#     st.session_state.messages = []

# # =======================
# # Sidebar: Chat History
# # =======================
# st.sidebar.markdown("""
#     <div style='margin-top:-20px; margin-bottom:10px;'>
#         <h1 style='font-size:28px; color:#004080; font-weight:bold;'>💬 Chat History</h1>
#     </div>
# """, unsafe_allow_html=True)

# if st.sidebar.button("🗑️ Clear Chat"):
#     st.session_state.chat_history = []
#     st.session_state.messages = []
#     st.session_state.last_sources = []
#     st.sidebar.success("Chat cleared.")

# if st.session_state.messages:
#     for i, msg in enumerate(st.session_state.messages, start=1):
#         query_preview = msg["query"][:40] + "..." if len(msg["query"]) > 40 else msg["query"]
#         with st.sidebar.expander(f"Q{i}: {query_preview}"):
#             st.markdown(msg["answer"])
# else:
#     st.sidebar.info("No chat history yet. Run a query to see it here.")

# st.markdown("""
#     <style>
#     body {
#         background-color: #e6f0ff !important;
#     }
#     </style>
# """, unsafe_allow_html=True)

# st.markdown("""
#     <style>
#     body {
#         background-color: #e6f0ff !important;
#     }
#     </style>
# """, unsafe_allow_html=True)

# st.markdown("""
#     <style>
#     html, body {
#         font-family: 'Segoe UI', sans-serif;
#         background-color: #e6f0ff;
#         color: #333;
#     }
#     .block-container {
#         padding: 2rem;
#         background-color: #e6f0ff;
#         border-radius: 10px;
#         box-shadow: 0 2px 10px rgba(0,0,0,0.05);
#     }
#     .stTextInput > div > input {
#         font-size: 16px;
#         padding: 0.6rem;
#         border-radius: 6px;
#         border: 1px solid #ccc;
#     }
#     .stButton > button {
#         background-color: #0066cc;
#         color: white;
#         font-weight: bold;
#         border-radius: 6px;
#         padding: 0.5rem 1.2rem;
#         border: none;
#     }
#     .stCheckbox > label {
#         font-size: 15px;
#     }
#     .stExpander > div > div {
#         background-color: #f9f9f9;
#         padding: 0.7rem;
#         border-radius: 6px;
#         border: 1px solid #ddd;
#     }
#     .stCaption {
#         font-size: 13px;
#         color: #666;
#     }
#     </style>
# """, unsafe_allow_html=True)

# # =======================
# # Sticky Header
# # =======================
# st.markdown("""
# <div style="position:fixed; top:0; left:0; right:0; margin-left:auto; margin-right:auto; max-width:85%; z-index:999; background: linear-gradient(to right, #0066cc, #3399ff); padding:10px 16px; border-radius:8px; box-shadow: 0 2px 6px rgba(0,0,0,0.1);">
#     <h2 style="color:white; text-align:center; margin:4px 0;">RESEARCH-AI</h2>
#     <p style="color:white; text-align:center; font-size:16px; margin:0;">Your AI-powered Research Companion</p>
# </div>
# """, unsafe_allow_html=True)

# # =======================
# # Controls
# # =======================
# col1, col2 = st.columns([3, 1])
# with col1:
#     query = st.text_input(
#         "🔍 Enter your research question:",
#         placeholder="e.g. How can holonomic quantum gates be improved under environmental noise?"
#     )
# with col2:
#     show_debug = st.checkbox("Show retrieved context", value=False)

# # Filters
# with st.expander("🔎 Filters"):
#     author_filter = st.text_input("Filter by author (optional):", placeholder="e.g. Koichi Fujii")
#     category_filter = st.text_input("Filter by category (optional):", placeholder="e.g. Quantum Physics")
#     year_filter = st.text_input("Filter by year (optional):", placeholder="e.g. 2021")

# # =======================
# # Submit Button
# # =======================
# if st.button("Run RAG Query") and query.strip():
#     st.session_state.chat_history.append({"role": "user", "content": query})

#     with st.spinner("Retrieving context and generating answer..."):
#         answer, sources = search_and_answer(
#             query,
#             chat_history=st.session_state.chat_history,
#             author=author_filter.strip() if author_filter else None,
#             category=category_filter.strip() if category_filter else None,
#             year=year_filter.strip() if year_filter else None
#         )

#     st.session_state.chat_history.append({"role": "assistant", "content": answer})
#     st.session_state.last_sources = sources
#     st.session_state.messages.append({
#         "query": query,
#         "answer": answer,
#         "sources": sources
#     })

# # =======================
# # Display conversation
# # =======================
# if st.session_state.messages:
#     st.subheader("🧠 Conversation")
#     for i, msg in enumerate(st.session_state.messages, start=1):
#         st.markdown(f"**Q{i}:** {msg['query']}")
#         if "No relevant documents" in msg["answer"] or "I cannot find" in msg["answer"]:
#             st.warning("No relevant papers found for this query. Try rephrasing or asking about another topic.")
#         else:
#             st.markdown(msg["answer"])

#         sources = msg.get("sources", [])
#         if sources:
#             with st.expander(f"📚 Sources for Q{i}"):
#                 for j, src in enumerate(sources, start=1):
#                     st.markdown(f"**[{j}] {src['title']}**")
#                     st.markdown(f"- **Authors:** {src['authors']}")
#                     st.markdown(f"- **Similarity Score:** `{src['score']:.4f}`")
#                     st.markdown(f"- **Index in FAISS:** `{src['index']}`")

#                 # Citation export
#                 citation_texts = []
#                 for src in sources:
#                     title = src.get("title", "Untitled")
#                     authors_val = src.get("authors", [])
#                     authors = ", ".join(authors_val) if isinstance(authors_val, list) else str(authors_val)
#                     citation = f"{authors} (arXiv). {title}."
#                     citation_texts.append(citation)
#                 full_citation_block = "\n".join(citation_texts)
#                 st.text_area("📋 Exportable citations", value=full_citation_block, height=120)
#                 st.download_button(
#                     label="⬇️ Download citations",
#                     data=full_citation_block,
#                     file_name=f"citations_q{i}.txt",
#                     mime="text/plain",
#                     key=f"download_q{i}"
#                 )

#         # =======================
#         # Visual Analytics: Score Distribution
#         # =======================
#         scores = [s["score"] for s in sources]
#         titles = [s["title"][:40] + "..." if len(s["title"]) > 40 else s["title"] for s in sources]

#         if scores and titles:
#             fig, ax = plt.subplots(figsize=(8, len(titles) * 0.6))  # wider and taller
#             ax.barh(titles, scores, color="skyblue")
#             ax.set_xlabel("Relevance Score")
#             ax.set_title("Score Distribution of Retrieved Papers")
#             ax.tick_params(axis='y', labelsize=10)
#             st.pyplot(fig)

#         if show_debug and sources:
#             st.markdown(f"**🧾 Retrieved Context for Q{i}**")
#             try:
#                 with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
#                     papers = json.load(f)
#                 context_blocks = []
#                 for k, src in enumerate(sources, start=1):
#                     idx = src["index"]
#                     if 0 <= idx < len(papers):
#                         paper = papers[idx]
#                         title = paper.get("title", "No Title")
#                         authors = paper.get("authors", "")
#                         content = paper.get("chunk_text") or paper.get("text") or paper.get("abstract") or ""
#                         block = f"[{k}] Title: {title}\nAuthors: {authors}\nContent: {content}\n"
#                         context_blocks.append(block)
#                 if context_blocks:
#                     st.text("\n\n".join(context_blocks[:3]))
#                 else:
#                     st.info("No context blocks available for these sources.")
#             except Exception as e:
#                 st.error(f"Could not load context: {e}")
# else:
#     st.info("Enter a question and click 'Run RAG Query' to begin. Your conversation will appear here as you ask questions.")

# # =======================
# # Summarization UI
# # =======================
# st.subheader(" Paper Summarization")

# summarize_toggle = st.checkbox("Summarize a specific paper")

# if summarize_toggle:
#     try:
#         with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
#             papers = json.load(f)
#         titles = [p.get("title", "No Title") for p in papers[:50]]
#         selected_title = st.selectbox("Select a paper to summarize:", titles)

#         if st.button("Summarize Paper"):
#             with st.spinner("Generating summary..."):
#                 summary = summarize_paper_by_title(selected_title)
#             st.markdown("### 📄 Summary")
#             st.markdown(summary)
#     except Exception as e:
#         st.error(f"Could not load papers for summarization: {e}")

# st.markdown("</div>", unsafe_allow_html=True)
# st.markdown("</div>", unsafe_allow_html=True)





# import matplotlib.pyplot as plt
# import streamlit as st
# import json
# from rag_query import search_and_answer

# def summarize_paper_by_title(title):
#     """Find chunks matching the selected title and summarize them using Dial API."""
#     try:
#         with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
#             papers = json.load(f)
#     except Exception as e:
#         return f"❌ Failed to load embeddings: {e}"

#     matching_chunks = [
#         p.get("chunk_text") or p.get("text") or p.get("abstract") or p.get("title")
#         for p in papers if p.get("title", "").strip() == title.strip()
#     ]
#     if not matching_chunks:
#         return "❌ No chunks found for the selected paper."

#     context = "\n\n".join(matching_chunks)
#     context = context[:3500]

#     from openai import AzureOpenAI
#     client = AzureOpenAI(
#         api_key="dial-8cgs24mz11f17skiwogufit8zum",
#         api_version="2024-02-01",
#         azure_endpoint="https://ai-proxy.lab.epam.com"
#     )

#     messages = [
#         {
#             "role": "system",
#             "content": "You are a research assistant. Summarize the following paper content clearly and concisely."
#         },
#         {
#             "role": "user",
#             "content": f"CONTENT:\n{context}\n\nPlease summarize this paper."
#         }
#     ]

#     try:
#         resp = client.chat.completions.create(
#             model="gpt-4o-mini-2024-07-18",
#             messages=messages,
#             temperature=0.3,
#             max_tokens=600
#         )
#         return resp.choices[0].message.content.strip()
#     except Exception as e:
#         return f"❌ Error during summarization: {e}"

# # =======================
# # Streamlit UI Setup (Styled)
# # =======================
# st.set_page_config(
#     page_title="AI Research Assistant",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )


# st.markdown("""
#     <style>
#     /* Hide Streamlit default header */
#     header[data-testid="stHeader"] {
#         display: none;
#     }
#     </style>
# """, unsafe_allow_html=True)

# st.markdown("<div style='padding-top:140px;'>", unsafe_allow_html=True)

# # =======================
# # Session state
# # =======================
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []
# if "last_sources" not in st.session_state:
#     st.session_state.last_sources = []
# if "messages" not in st.session_state:
#     st.session_state.messages = []

# # =======================
# # Sidebar: Chat History
# # =======================
# st.sidebar.markdown("""
#     <div style='margin-top:-20px; margin-bottom:10px;'>
#         <h1 style='font-size:28px; color:#004080; font-weight:bold;'>💬 Chat History</h1>
#     </div>
# """, unsafe_allow_html=True)

# if st.sidebar.button("🗑️ Clear Chat"):
#     st.session_state.chat_history = []
#     st.session_state.messages = []
#     st.session_state.last_sources = []
#     st.sidebar.success("Chat cleared.")

# if st.session_state.messages:
#     for i, msg in enumerate(st.session_state.messages, start=1):
#         query_preview = msg["query"][:40] + "..." if len(msg["query"]) > 40 else msg["query"]
#         with st.sidebar.expander(f"Q{i}: {query_preview}"):
#             st.markdown(msg["answer"])
# else:
#     st.sidebar.info("No chat history yet. Run a query to see it here.")

# st.markdown("""
#     <style>
#     body {
#         background-color: #e6f0ff !important;
#     }
#     </style>
# """, unsafe_allow_html=True)

# st.markdown("""
#     <style>
#     body {
#         background-color: #e6f0ff !important;
#     }
#     </style>
# """, unsafe_allow_html=True)

# st.markdown("""
#     <style>
#     html, body {
#         font-family: 'Segoe UI', sans-serif;
#         background-color: #e6f0ff;
#         color: #333;
#     }
#     .block-container {
#         padding: 2rem;
#         background-color: #e6f0ff;
#         border-radius: 10px;
#         box-shadow: 0 2px 10px rgba(0,0,0,0.05);
#     }
#     .stTextInput > div > input {
#         font-size: 16px;
#         padding: 0.6rem;
#         border-radius: 6px;
#         border: 1px solid #ccc;
#     }
#     .stButton > button {
#         background-color: #0066cc;
#         color: white;
#         font-weight: bold;
#         border-radius: 6px;
#         padding: 0.5rem 1.2rem;
#         border: none;
#     }
#     .stCheckbox > label {
#         font-size: 15px;
#     }
#     .stExpander > div > div {
#         background-color: #f9f9f9;
#         padding: 0.7rem;
#         border-radius: 6px;
#         border: 1px solid #ddd;
#     }
#     .stCaption {
#         font-size: 13px;
#         color: #666;
#     }
#     </style>
# """, unsafe_allow_html=True)

# # =======================
# # Sticky Header
# # =======================
# st.markdown("""
# <div style="position:fixed; top:0; left:0; right:0; margin-left:auto; margin-right:auto; max-width:85%; z-index:999; background: linear-gradient(to right, #0066cc, #3399ff); padding:10px 16px; border-radius:8px; box-shadow: 0 2px 6px rgba(0,0,0,0.1);">
#     <h2 style="color:white; text-align:center; margin:4px 0;">RESEARCH-AI</h2>
#     <p style="color:white; text-align:center; font-size:16px; margin:0;">Your AI-powered Research Companion</p>
# </div>
# """, unsafe_allow_html=True)

# # >>> THIS IS THE NEW PART: push sidebar below the fixed header <<<
# st.markdown("""
# <style>
# section[data-testid="stSidebar"] > div:first-child {
#     padding-top: 140px !important;
# }
# </style>
# """, unsafe_allow_html=True)

# # =======================
# # Controls
# # =======================
# col1, col2 = st.columns([3, 1])
# with col1:
#     query = st.text_input(
#         "🔍 Enter your research question:",
#         placeholder="e.g. How can holonomic quantum gates be improved under environmental noise?"
#     )
# with col2:
#     show_debug = st.checkbox("Show retrieved context", value=False)

# # Filters
# with st.expander("🔎 Filters"):
#     author_filter = st.text_input("Filter by author (optional):", placeholder="e.g. Koichi Fujii")
#     category_filter = st.text_input("Filter by category (optional):", placeholder="e.g. Quantum Physics")
#     year_filter = st.text_input("Filter by year (optional):", placeholder="e.g. 2021")

# # =======================
# # Submit Button
# # =======================
# if st.button("Run RAG Query") and query.strip():
#     st.session_state.chat_history.append({"role": "user", "content": query})

#     with st.spinner("Retrieving context and generating answer..."):
#         answer, sources = search_and_answer(
#             query,
#             chat_history=st.session_state.chat_history,
#             author=author_filter.strip() if author_filter else None,
#             category=category_filter.strip() if category_filter else None,
#             year=year_filter.strip() if year_filter else None
#         )

#     st.session_state.chat_history.append({"role": "assistant", "content": answer})
#     st.session_state.last_sources = sources
#     st.session_state.messages.append({
#         "query": query,
#         "answer": answer,
#         "sources": sources
#     })

# # =======================
# # Display conversation
# # =======================
# if st.session_state.messages:
#     st.subheader("🧠 Conversation")
#     for i, msg in enumerate(st.session_state.messages, start=1):
#         st.markdown(f"**Q{i}:** {msg['query']}")
#         if "No relevant documents" in msg["answer"] or "I cannot find" in msg["answer"]:
#             st.warning("No relevant papers found for this query. Try rephrasing or asking about another topic.")
#         else:
#             st.markdown(msg["answer"])

#         sources = msg.get("sources", [])
#         if sources:
#             with st.expander(f"📚 Sources for Q{i}"):
#                 for j, src in enumerate(sources, start=1):
#                     st.markdown(f"**[{j}] {src['title']}**")
#                     st.markdown(f"- **Authors:** {src['authors']}")
#                     st.markdown(f"- **Similarity Score:** `{src['score']:.4f}`")
#                     st.markdown(f"- **Index in FAISS:** `{src['index']}`")

#                 # Citation export
#                 citation_texts = []
#                 for src in sources:
#                     title = src.get("title", "Untitled")
#                     authors_val = src.get("authors", [])
#                     authors = ", ".join(authors_val) if isinstance(authors_val, list) else str(authors_val)
#                     citation = f"{authors} (arXiv). {title}."
#                     citation_texts.append(citation)
#                 full_citation_block = "\n".join(citation_texts)
#                 st.text_area("📋 Exportable citations", value=full_citation_block, height=120)
#                 st.download_button(
#                     label="⬇️ Download citations",
#                     data=full_citation_block,
#                     file_name=f"citations_q{i}.txt",
#                     mime="text/plain",
#                     key=f"download_q{i}"
#                 )

#         # =======================
#         # Visual Analytics: Score Distribution
#         # =======================
#         scores = [s["score"] for s in sources]
#         titles = [s["title"][:40] + "..." if len(s["title"]) > 40 else s["title"] for s in sources]

#         if scores and titles:
#             fig, ax = plt.subplots(figsize=(8, len(titles) * 0.6))  # wider and taller
#             ax.barh(titles, scores, color="skyblue")
#             ax.set_xlabel("Relevance Score")
#             ax.set_title("Score Distribution of Retrieved Papers")
#             ax.tick_params(axis='y', labelsize=10)
#             st.pyplot(fig)

#         if show_debug and sources:
#             st.markdown(f"**🧾 Retrieved Context for Q{i}**")
#             try:
#                 with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
#                     papers = json.load(f)
#                 context_blocks = []
#                 for k, src in enumerate(sources, start=1):
#                     idx = src["index"]
#                     if 0 <= idx < len(papers):
#                         paper = papers[idx]
#                         title = paper.get("title", "No Title")
#                         authors = paper.get("authors", "")
#                         content = paper.get("chunk_text") or paper.get("text") or paper.get("abstract") or ""
#                         block = f"[{k}] Title: {title}\nAuthors: {authors}\nContent: {content}\n"
#                         context_blocks.append(block)
#                 if context_blocks:
#                     st.text("\n\n".join(context_blocks[:3]))
#                 else:
#                     st.info("No context blocks available for these sources.")
#             except Exception as e:
#                 st.error(f"Could not load context: {e}")
# else:
#     st.info("Enter a question and click 'Run RAG Query' to begin. Your conversation will appear here as you ask questions.")

# # =======================
# # Summarization UI
# # =======================
# st.subheader(" Paper Summarization")

# summarize_toggle = st.checkbox("Summarize a specific paper")

# if summarize_toggle:
#     try:
#         with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
#             papers = json.load(f)
#         titles = [p.get("title", "No Title") for p in papers[:50]]
#         selected_title = st.selectbox("Select a paper to summarize:", titles)

#         if st.button("Summarize Paper"):
#             with st.spinner("Generating summary..."):
#                 summary = summarize_paper_by_title(selected_title)
#             st.markdown("### 📄 Summary")
#             st.markdown(summary)
#     except Exception as e:
#         st.error(f"Could not load papers for summarization: {e}")

# st.markdown("</div>", unsafe_allow_html=True)
# st.markdown("</div>", unsafe_allow_html=True)




# import matplotlib.pyplot as plt
# import streamlit as st
# import json
# from rag_query import search_and_answer

# def summarize_paper_by_title(title):
#     """Find chunks matching the selected title and summarize them using Dial API."""
#     try:
#         with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
#             papers = json.load(f)
#     except Exception as e:
#         return f"❌ Failed to load embeddings: {e}"

#     matching_chunks = [
#         p.get("chunk_text") or p.get("text") or p.get("abstract") or p.get("title")
#         for p in papers if p.get("title", "").strip() == title.strip()
#     ]
#     if not matching_chunks:
#         return "❌ No chunks found for the selected paper."

#     context = "\n\n".join(matching_chunks)
#     context = context[:3500]

#     from openai import AzureOpenAI
#     client = AzureOpenAI(
#         api_key="dial-8cgs24mz11f17skiwogufit8zum",
#         api_version="2024-02-01",
#         azure_endpoint="https://ai-proxy.lab.epam.com"
#     )

#     messages = [
#         {
#             "role": "system",
#             "content": "You are a research assistant. Summarize the following paper content clearly and concisely."
#         },
#         {
#             "role": "user",
#             "content": f"CONTENT:\n{context}\n\nPlease summarize this paper."
#         }
#     ]

#     try:
#         resp = client.chat.completions.create(
#             model="gpt-4o-mini-2024-07-18",
#             messages=messages,
#             temperature=0.3,
#             max_tokens=600
#         )
#         return resp.choices[0].message.content.strip()
#     except Exception as e:
#         return f"❌ Error during summarization: {e}"


# # =======================
# # Streamlit UI Setup
# # =======================
# st.set_page_config(
#     page_title="AI Research Assistant",
#     layout="wide",
#     initial_sidebar_state="expanded"  # force sidebar to be visible
# )

# # =======================
# # Session state
# # =======================
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []
# if "last_sources" not in st.session_state:
#     st.session_state.last_sources = []
# if "messages" not in st.session_state:
#     st.session_state.messages = []


# # =======================
# # Sidebar: Chat History + Clear Button
# # =======================
# st.sidebar.markdown(
#     "<h2 style='font-size:24px; color:#0066cc; margin-bottom:10px;'>💬 Chat History</h2>",
#     unsafe_allow_html=True,
# )

# if st.sidebar.button("🗑️ Clear Chat"):
#     st.session_state.chat_history = []
#     st.session_state.messages = []
#     st.session_state.last_sources = []
#     st.sidebar.success("Chat cleared.")

# if st.session_state.messages:
#     for i, msg in enumerate(st.session_state.messages, start=1):
#         query_preview = msg["query"][:40] + "..." if len(msg["query"]) > 40 else msg["query"]
#         with st.sidebar.expander(f"Q{i}: {query_preview}"):
#             st.markdown(msg["answer"])
# else:
#     st.sidebar.info("No chat history yet. Run a query to see it here.")


# # =======================
# # Global styling
# # =======================
# st.markdown(
#     """
#     <style>
#     html, body {
#         font-family: 'Segoe UI', sans-serif;
#         background-color: #e6f0ff;
#         color: #333;
#     }
#     .block-container {
#         padding: 2rem;
#         background-color: #e6f0ff;
#         border-radius: 10px;
#         box-shadow: 0 2px 10px rgba(0,0,0,0.05);
#     }
#     .stTextInput > div > input {
#         font-size: 16px;
#         padding: 0.6rem;
#         border-radius: 6px;
#         border: 1px solid #ccc;
#     }
#     .stButton > button {
#         background-color: #0066cc;
#         color: white;
#         font-weight: bold;
#         border-radius: 6px;
#         padding: 0.5rem 1.2rem;
#         border: none;
#     }
#     .stCheckbox > label {
#         font-size: 15px;
#     }
#     .stExpander > div > div {
#         background-color: #f9f9f9;
#         padding: 0.7rem;
#         border-radius: 6px;
#         border: 1px solid #ddd;
#     }
#     .stCaption {
#         font-size: 13px;
#         color: #666;
#     }
#     </style>
#     """,
#     unsafe_allow_html=True,
# )

# # Simple title (no fixed header now, to avoid conflicts with sidebar)
# st.title("RESEARCH-AI")
# st.write("Your AI-powered Research Companion")


# # =======================
# # Controls
# # =======================
# col1, col2 = st.columns([3, 1])
# with col1:
#     query = st.text_input(
#         "🔍 Enter your research question:",
#         placeholder="e.g. How can holonomic quantum gates be improved under environmental noise?"
#     )
# with col2:
#     show_debug = st.checkbox("Show retrieved context", value=False)

# # Filters
# with st.expander("🔎 Filters"):
#     author_filter = st.text_input("Filter by author (optional):", placeholder="e.g. Koichi Fujii")
#     category_filter = st.text_input("Filter by category (optional):", placeholder="e.g. Quantum Physics")
#     year_filter = st.text_input("Filter by year (optional):", placeholder="e.g. 2021")


# # =======================
# # Submit Button
# # =======================
# if st.button("Run RAG Query") and query.strip():
#     st.session_state.chat_history.append({"role": "user", "content": query})

#     with st.spinner("Retrieving context and generating answer..."):
#         answer, sources = search_and_answer(
#             query,
#             chat_history=st.session_state.chat_history,
#             author=author_filter.strip() if author_filter else None,
#             category=category_filter.strip() if category_filter else None,
#             year=year_filter.strip() if year_filter else None,
#         )

#     st.session_state.chat_history.append({"role": "assistant", "content": answer})
#     st.session_state.last_sources = sources
#     st.session_state.messages.append(
#         {
#             "query": query,
#             "answer": answer,
#             "sources": sources,
#         }
#     )


# # =======================
# # Display conversation
# # =======================
# if st.session_state.messages:
#     st.subheader("🧠 Conversation")
#     for i, msg in enumerate(st.session_state.messages, start=1):
#         st.markdown(f"**Q{i}:** {msg['query']}")
#         if "No relevant documents" in msg["answer"] or "I cannot find" in msg["answer"]:
#             st.warning("No relevant papers found for this query. Try rephrasing or asking about another topic.")
#         else:
#             st.markdown(msg["answer"])

#         sources = msg.get("sources", [])
#         if sources:
#             with st.expander(f"📚 Sources for Q{i}"):
#                 for j, src in enumerate(sources, start=1):
#                     st.markdown(f"**[{j}] {src['title']}**")
#                     st.markdown(f"- **Authors:** {src['authors']}")
#                     st.markdown(f"- **Similarity Score:** `{src['score']:.4f}`")
#                     st.markdown(f"- **Index in FAISS:** `{src['index']}`")

#                 # Citation export
#                 citation_texts = []
#                 for src in sources:
#                     title = src.get("title", "Untitled")
#                     authors_val = src.get("authors", [])
#                     authors = ", ".join(authors_val) if isinstance(authors_val, list) else str(authors_val)
#                     citation = f"{authors} (arXiv). {title}."
#                     citation_texts.append(citation)
#                 full_citation_block = "\n".join(citation_texts)
#                 st.text_area("📋 Exportable citations", value=full_citation_block, height=120)
#                 st.download_button(
#                     label="⬇️ Download citations",
#                     data=full_citation_block,
#                     file_name=f"citations_q{i}.txt",
#                     mime="text/plain",
#                     key=f"download_q{i}",
#                 )

#         # =======================
#         # Visual Analytics: Score Distribution
#         # =======================
#         scores = [s["score"] for s in sources]
#         titles = [
#             s["title"][:40] + "..." if len(s["title"]) > 40 else s["title"]
#             for s in sources
#         ]

#         if scores and titles:
#             fig, ax = plt.subplots(figsize=(8, len(titles) * 0.6))
#             ax.barh(titles, scores, color="skyblue")
#             ax.set_xlabel("Relevance Score")
#             ax.set_title("Score Distribution of Retrieved Papers")
#             ax.tick_params(axis="y", labelsize=10)
#             st.pyplot(fig)

#         if show_debug and sources:
#             st.markdown(f"**🧾 Retrieved Context for Q{i}**")
#             try:
#                 with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
#                     papers = json.load(f)
#                 context_blocks = []
#                 for k, src in enumerate(sources, start=1):
#                     idx = src["index"]
#                     if 0 <= idx < len(papers):
#                         paper = papers[idx]
#                         title = paper.get("title", "No Title")
#                         authors = paper.get("authors", "")
#                         content = (
#                             paper.get("chunk_text")
#                             or paper.get("text")
#                             or paper.get("abstract")
#                             or ""
#                         )
#                         block = f"[{k}] Title: {title}\nAuthors: {authors}\nContent: {content}\n"
#                         context_blocks.append(block)
#                 if context_blocks:
#                     st.text("\n\n".join(context_blocks[:3]))
#                 else:
#                     st.info("No context blocks available for these sources.")
#             except Exception as e:
#                 st.error(f"Could not load context: {e}")
# else:
#     st.info(
#         "Enter a question and click 'Run RAG Query' to begin. "
#         "Your conversation will appear here as you ask questions."
#     )

# # =======================
# # Summarization UI
# # =======================
# st.subheader("Paper Summarization")

# summarize_toggle = st.checkbox("Summarize a specific paper")

# if summarize_toggle:
#     try:
#         with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
#             papers = json.load(f)
#         titles = [p.get("title", "No Title") for p in papers[:50]]
#         selected_title = st.selectbox("Select a paper to summarize:", titles)

#         if st.button("Summarize Paper"):
#             with st.spinner("Generating summary..."):
#                 summary = summarize_paper_by_title(selected_title)
#             st.markdown("### 📄 Summary")
#             st.markdown(summary)
#     except Exception as e:
#         st.error(f"Could not load papers for summarization: {e}")




# import matplotlib.pyplot as plt
# import streamlit as st
# import json
# from rag_query import search_and_answer


# def summarize_paper_by_title(title):
#     """Find chunks matching the selected title and summarize them using Dial API."""
#     try:
#         with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
#             papers = json.load(f)
#     except Exception as e:
#         return f"❌ Failed to load embeddings: {e}"

#     matching_chunks = [
#         p.get("chunk_text") or p.get("text") or p.get("abstract") or p.get("title")
#         for p in papers
#         if p.get("title", "").strip() == title.strip()
#     ]
#     if not matching_chunks:
#         return "❌ No chunks found for the selected paper."

#     context = "\n\n".join(matching_chunks)
#     context = context[:3500]

#     from openai import AzureOpenAI

#     client = AzureOpenAI(
#         api_key="dial-8cgs24mz11f17skiwogufit8zum",
#         api_version="2024-02-01",
#         azure_endpoint="https://ai-proxy.lab.epam.com",
#     )

#     messages = [
#         {
#             "role": "system",
#             "content": "You are a research assistant. Summarize the following paper content clearly and concisely.",
#         },
#         {
#             "role": "user",
#             "content": f"CONTENT:\n{context}\n\nPlease summarize this paper.",
#         },
#     ]

#     try:
#         resp = client.chat.completions.create(
#             model="gpt-4o-mini-2024-07-18",
#             messages=messages,
#             temperature=0.3,
#             max_tokens=600,
#         )
#         return resp.choices[0].message.content.strip()
#     except Exception as e:
#         return f"❌ Error during summarization: {e}"


# # =======================
# # Streamlit UI Setup
# # =======================
# st.set_page_config(
#     page_title="RESEARCH-AI",
#     layout="wide",
#     initial_sidebar_state="expanded",
# )

# # =======================
# # Session state
# # =======================
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []
# if "last_sources" not in st.session_state:
#     st.session_state.last_sources = []
# if "messages" not in st.session_state:
#     st.session_state.messages = []


# # =======================
# # Global styling
# # =======================
# st.markdown(
#     """
#     <style>
#     :root {
#         --primary: #0052cc;
#         --primary-soft: #e6f0ff;
#         --accent: #ff7a59;
#         --bg-main: #edf3ff;
#     }

#     html, body {
#         font-family: "Segoe UI", system-ui, -apple-system, BlinkMacSystemFont, sans-serif;
#         background-color: var(--bg-main);
#     }

#     .block-container {
#         padding-top: 1.5rem;
#         padding-bottom: 3rem;
#         max-width: 1200px;
#     }

#     /* Hero header card */
#     .hero-card {
#         background: linear-gradient(120deg, #0052cc, #2d8cff);
#         border-radius: 18px;
#         padding: 20px 24px 18px 24px;
#         margin-bottom: 22px;
#         color: white;
#         box-shadow: 0 14px 35px rgba(0, 0, 0, 0.18);
#     }
#     .hero-title {
#         font-size: 34px;
#         font-weight: 800;
#         letter-spacing: 0.03em;
#         margin-bottom: 0px;
#     }
#     .hero-subtitle {
#         margin-top: 4px;
#         opacity: 0.9;
#         font-size: 16px;
#     }

#     /* Input panel */
#     .panel {
#         background: white;
#         border-radius: 16px;
#         padding: 18px 20px 16px 20px;
#         box-shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
#         margin-bottom: 16px;
#         border: 1px solid rgba(148, 163, 184, 0.18);
#     }

#     .stTextInput > div > input {
#         font-size: 15px;
#         padding: 0.6rem 0.75rem;
#         border-radius: 10px;
#         border: 1px solid #cbd5e1;
#         background-color: #f8fafc;
#     }

#     .stButton > button {
#         background: linear-gradient(120deg, #0052cc, #2d8cff);
#         color: white;
#         font-weight: 600;
#         border-radius: 999px;
#         padding: 0.55rem 1.65rem;
#         border: none;
#         box-shadow: 0 6px 12px rgba(37, 99, 235, 0.35);
#     }
#     .stButton > button:hover {
#         filter: brightness(1.03);
#         transform: translateY(-1px);
#         box-shadow: 0 10px 24px rgba(37, 99, 235, 0.35);
#     }

#     .stCheckbox > label {
#         font-size: 14px;
#     }

#     .stExpander > div > div {
#         background-color: #f8fafc;
#         border-radius: 10px;
#         border: 1px solid #e2e8f0;
#     }

#     /* Conversation header */
#     .conversation-title {
#         font-size: 24px;
#         font-weight: 800;
#         margin-top: 12px;
#         margin-bottom: 6px;
#         display: flex;
#         align-items: center;
#         gap: 8px;
#     }
#     .conversation-title span.icon {
#         font-size: 22px;
#     }

#     /* Chat bubbles */
#     .q-bubble {
#         background: white;
#         border-radius: 14px;
#         padding: 10px 14px;
#         border: 1px solid #cbd5e1;
#         margin-bottom: 4px;
#         font-weight: 600;
#     }
#     .a-bubble {
#         background: #f9fafb;
#         border-radius: 14px;
#         padding: 12px 14px;
#         border: 1px solid #e2e8f0;
#         margin-bottom: 10px;
#     }

#     /* Sidebar styling */
#     section[data-testid="stSidebar"] {
#         background: linear-gradient(180deg, #f4f7ff, #e4ecff);
#         border-right: 1px solid #c7d2fe;
#     }
#     section[data-testid="stSidebar"] .sidebar-inner {
#         padding-top: 8px;
#     }
#     .sidebar-title {
#         font-size: 22px;
#         font-weight: 800;
#         color: #0052cc;
#         margin-bottom: 12px;
#         display: flex;
#         align-items: center;
#         gap: 8px;
#     }
#     .sidebar-title span.icon {
#         font-size: 22px;
#     }

#     .sidebar-clear {
#         width: 100%;
#         border-radius: 999px !important;
#         font-weight: 600 !important;
#     }

#     .sidebar-expander > div {
#         border-radius: 12px !important;
#         border: 1px solid #cbd5e1 !important;
#         background: #f8fafc !important;
#     }
#     </style>
#     """,
#     unsafe_allow_html=True,
# )

# # =======================
# # Sidebar: Chat History + Clear Button
# # =======================
# with st.sidebar:
#     st.markdown("<div class='sidebar-inner'>", unsafe_allow_html=True)

#     st.markdown(
#         "<div class='sidebar-title'><span class='icon'>💬</span>"
#         "<span>Chat History</span></div>",
#         unsafe_allow_html=True,
#     )

#     clear_btn = st.button("🗑️ Clear Chat", use_container_width=True)
#     if clear_btn:
#         st.session_state.chat_history = []
#         st.session_state.messages = []
#         st.session_state.last_sources = []
#         st.success("Chat cleared.")

#     if st.session_state.messages:
#         for i, msg in enumerate(st.session_state.messages, start=1):
#             query_preview = msg["query"][:42] + "..." if len(msg["query"]) > 42 else msg["query"]
#             with st.expander(f"Q{i}: {query_preview}", icon="💡"):
#                 st.markdown(msg["answer"])
#     else:
#         st.info("No chat yet. Ask your first question!")

#     st.markdown("</div>", unsafe_allow_html=True)

# # =======================
# # Hero header
# # =======================
# st.markdown(
#     """
#     <div class="hero-card">
#         <div class="hero-title">RESEARCH-AI</div>
#         <div class="hero-subtitle">
#             Your AI-powered companion for exploring research papers, querying embeddings, and generating summaries.
#         </div>
#     </div>
#     """,
#     unsafe_allow_html=True,
# )

# # =======================
# # Query panel
# # =======================
# st.markdown('<div class="panel">', unsafe_allow_html=True)

# col1, col2 = st.columns([3.5, 1])
# with col1:
#     query = st.text_input(
#         "🔍 Enter your research question:",
#         placeholder="e.g. How can holonomic quantum gates be improved under environmental noise?",
#     )
# with col2:
#     show_debug = st.checkbox("Show retrieved context", value=False)

# with st.expander("🔎 Filters (optional)"):
#     author_filter = st.text_input("Filter by author", placeholder="e.g. Koichi Fujii")
#     category_filter = st.text_input("Filter by category", placeholder="e.g. Quantum Physics")
#     year_filter = st.text_input("Filter by year", placeholder="e.g. 2021")

# run_col, _ = st.columns([1, 3])
# with run_col:
#     run_query = st.button("Run RAG Query")

# st.markdown("</div>", unsafe_allow_html=True)

# # =======================
# # Submit Button logic
# # =======================
# if run_query and query.strip():
#     st.session_state.chat_history.append({"role": "user", "content": query})

#     with st.spinner("🔎 Retrieving context and generating answer..."):
#         answer, sources = search_and_answer(
#             query,
#             chat_history=st.session_state.chat_history,
#             author=author_filter.strip() if author_filter else None,
#             category=category_filter.strip() if category_filter else None,
#             year=year_filter.strip() if year_filter else None,
#         )

#     st.session_state.chat_history.append({"role": "assistant", "content": answer})
#     st.session_state.last_sources = sources
#     st.session_state.messages.append(
#         {
#             "query": query,
#             "answer": answer,
#             "sources": sources,
#         }
#     )

# # =======================
# # Display conversation
# # =======================
# st.markdown(
#     "<div class='conversation-title'><span class='icon'>🧠</span>"
#     "<span>Conversation</span></div>",
#     unsafe_allow_html=True,
# )

# if st.session_state.messages:
#     for i, msg in enumerate(st.session_state.messages, start=1):
#         st.markdown(
#             f"<div class='q-bubble'>Q{i}: {msg['query']}</div>",
#             unsafe_allow_html=True,
#         )

#         if "No relevant documents" in msg["answer"] or "I cannot find" in msg["answer"]:
#             st.warning(
#                 "No relevant papers found for this query. Try rephrasing or asking about another topic."
#             )
#         else:
#             st.markdown(
#                 f"<div class='a-bubble'>{msg['answer']}</div>",
#                 unsafe_allow_html=True,
#             )

#         sources = msg.get("sources", [])
#         if sources:
#             with st.expander(f"📚 Sources for Q{i}"):
#                 for j, src in enumerate(sources, start=1):
#                     st.markdown(f"**[{j}] {src['title']}**")
#                     st.markdown(f"- **Authors:** {src['authors']}")
#                     st.markdown(f"- **Similarity Score:** `{src['score']:.4f}`")
#                     st.markdown(f"- **Index in FAISS:** `{src['index']}`")

#                 # Citation export
#                 citation_texts = []
#                 for src in sources:
#                     title = src.get("title", "Untitled")
#                     authors_val = src.get("authors", [])
#                     authors = (
#                         ", ".join(authors_val)
#                         if isinstance(authors_val, list)
#                         else str(authors_val)
#                     )
#                     citation = f"{authors} (arXiv). {title}."
#                     citation_texts.append(citation)
#                 full_citation_block = "\n".join(citation_texts)
#                 st.text_area(
#                     "📋 Exportable citations", value=full_citation_block, height=120
#                 )
#                 st.download_button(
#                     label="⬇️ Download citations",
#                     data=full_citation_block,
#                     file_name=f"citations_q{i}.txt",
#                     mime="text/plain",
#                     key=f"download_q{i}",
#                 )

#         # ===== Visual Analytics: Score Distribution =====
#         scores = [s["score"] for s in sources]
#         titles = [
#             s["title"][:40] + "..." if len(s["title"]) > 40 else s["title"]
#             for s in sources
#         ]

#         if scores and titles:
#             fig, ax = plt.subplots(figsize=(8, max(1, len(titles)) * 0.45))
#             ax.barh(titles, scores, color="skyblue")
#             ax.set_xlabel("Relevance Score")
#             ax.set_title("Score Distribution of Retrieved Papers")
#             ax.tick_params(axis="y", labelsize=9)
#             st.pyplot(fig)

#         if show_debug and sources:
#             st.markdown(f"**🧾 Retrieved Context for Q{i}**")
#             try:
#                 with open(
#                     "embeddings/paper_embeddings.json", "r", encoding="utf-8"
#                 ) as f:
#                     papers = json.load(f)
#                 context_blocks = []
#                 for k, src in enumerate(sources, start=1):
#                     idx = src["index"]
#                     if 0 <= idx < len(papers):
#                         paper = papers[idx]
#                         title = paper.get("title", "No Title")
#                         authors = paper.get("authors", "")
#                         content = (
#                             paper.get("chunk_text")
#                             or paper.get("text")
#                             or paper.get("abstract")
#                             or ""
#                         )
#                         block = (
#                             f"[{k}] Title: {title}\nAuthors: {authors}\nContent: {content}\n"
#                         )
#                         context_blocks.append(block)
#                 if context_blocks:
#                     st.text("\n\n".join(context_blocks[:3]))
#                 else:
#                     st.info("No context blocks available for these sources.")
#             except Exception as e:
#                 st.error(f"Could not load context: {e}")
# else:
#     st.info(
#         "Enter a question and click **Run RAG Query** to begin. "
#         "Your conversation will appear here as you ask questions."
#     )

# # =======================
# # Summarization UI
# # =======================
# st.markdown("### 📄 Paper Summarization")

# summarize_toggle = st.checkbox("Summarize a specific paper")

# if summarize_toggle:
#     try:
#         with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
#             papers = json.load(f)
#         titles = [p.get("title", "No Title") for p in papers[:50]]
#         selected_title = st.selectbox("Select a paper to summarize:", titles)

#         if st.button("Summarize Paper"):
#             with st.spinner("✍️ Generating summary..."):
#                 summary = summarize_paper_by_title(selected_title)
#             st.markdown("#### Summary")
#             st.markdown(summary)
#     except Exception as e:
#         st.error(f"Could not load papers for summarization: {e}")












# import matplotlib.pyplot as plt
# import streamlit as st
# import json
# from rag_query import search_and_answer


# def summarize_paper_by_title(title):
#     """Find chunks matching the selected title and summarize them using Dial API."""
#     try:
#         with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
#             papers = json.load(f)
#     except Exception as e:
#         return f"❌ Failed to load embeddings: {e}"

#     matching_chunks = [
#         p.get("chunk_text") or p.get("text") or p.get("abstract") or p.get("title")
#         for p in papers
#         if p.get("title", "").strip() == title.strip()
#     ]
#     if not matching_chunks:
#         return "❌ No chunks found for the selected paper."

#     context = "\n\n".join(matching_chunks)
#     context = context[:3500]

#     from openai import AzureOpenAI

#     client = AzureOpenAI(
#         api_key="dial-8cgs24mz11f17skiwogufit8zum",
#         api_version="2024-02-01",
#         azure_endpoint="https://ai-proxy.lab.epam.com",
#     )

#     messages = [
#         {
#             "role": "system",
#             "content": "You are a research assistant. Summarize the following paper content clearly and concisely.",
#         },
#         {
#             "role": "user",
#             "content": f"CONTENT:\n{context}\n\nPlease summarize this paper.",
#         },
#     ]

#     try:
#         resp = client.chat.completions.create(
#             model="gpt-4o-mini-2024-07-18",
#             messages=messages,
#             temperature=0.3,
#             max_tokens=600,
#         )
#         return resp.choices[0].message.content.strip()
#     except Exception as e:
#         return f"❌ Error during summarization: {e}"


# # =======================
# # Streamlit UI Setup
# # =======================
# st.set_page_config(
#     page_title="RESEARCH-AI",
#     layout="wide",
#     initial_sidebar_state="expanded",
# )

# # =======================
# # Session state
# # =======================
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []
# if "last_sources" not in st.session_state:
#     st.session_state.last_sources = []
# if "messages" not in st.session_state:
#     st.session_state.messages = []


# # =======================
# # Global styling
# # =======================
# st.markdown(
#     """
#     <style>
#     :root {
#         --primary: #0052cc;
#         --primary-soft: #e6f0ff;
#         --accent: #ff7a59;
#         --bg-main: #edf3ff;
#     }

#     html, body {
#         font-family: "Segoe UI", system-ui, -apple-system, BlinkMacSystemFont, sans-serif;
#         background-color: var(--bg-main);
#     }

#     .block-container {
#         padding-top: 3.5rem;      /* increased so hero doesn't touch/crop at top */
#         padding-bottom: 3rem;
#         max-width: 1200px;
#     }

#     /* Hero header card */
#     .hero-card {
#         background: linear-gradient(120deg, #0052cc, #2d8cff);
#         border-radius: 18px;
#         padding: 22px 26px 18px 26px;  /* slightly more padding */
#         margin-top: 10px;              /* push banner a bit down */
#         margin-bottom: 22px;
#         color: white;
#         box-shadow: 0 14px 35px rgba(0, 0, 0, 0.18);
#     }
#     .hero-title {
#         font-size: 34px;
#         font-weight: 800;
#         letter-spacing: 0.03em;
#         margin-bottom: 0px;
#     }
#     .hero-subtitle {
#         margin-top: 4px;
#         opacity: 0.9;
#         font-size: 16px;
#     }

#     /* Input panel */
#     .panel {
#         background: white;
#         border-radius: 16px;
#         padding: 18px 20px 16px 20px;
#         box-shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
#         margin-bottom: 16px;
#         border: 1px solid rgba(148, 163, 184, 0.18);
#     }

#     .stTextInput > div > input {
#         font-size: 15px;
#         padding: 0.6rem 0.75rem;
#         border-radius: 10px;
#         border: 1px solid #cbd5e1;
#         background-color: #f8fafc;
#     }

#     .stButton > button {
#         background: linear-gradient(120deg, #0052cc, #2d8cff);
#         color: white;
#         font-weight: 600;
#         border-radius: 999px;
#         padding: 0.55rem 1.65rem;
#         border: none;
#         box-shadow: 0 6px 12px rgba(37, 99, 235, 0.35);
#     }
#     .stButton > button:hover {
#         filter: brightness(1.03);
#         transform: translateY(-1px);
#         box-shadow: 0 10px 24px rgba(37, 99, 235, 0.35);
#     }

#     .stCheckbox > label {
#         font-size: 14px;
#     }

#     .stExpander > div > div {
#         background-color: #f8fafc;
#         border-radius: 10px;
#         border: 1px solid #e2e8f0;
#     }

#     /* Conversation header */
#     .conversation-title {
#         font-size: 24px;
#         font-weight: 800;
#         margin-top: 12px;
#         margin-bottom: 6px;
#         display: flex;
#         align-items: center;
#         gap: 8px;
#     }
#     .conversation-title span.icon {
#         font-size: 22px;
#     }

#     /* Chat bubbles */
#     .q-bubble {
#         background: white;
#         border-radius: 14px;
#         padding: 10px 14px;
#         border: 1px solid #cbd5e1;
#         margin-bottom: 4px;
#         font-weight: 600;
#     }
#     .a-bubble {
#         background: #f9fafb;
#         border-radius: 14px;
#         padding: 12px 14px;
#         border: 1px solid #e2e8f0;
#         margin-bottom: 10px;
#     }

#     /* Sidebar styling */
#     section[data-testid="stSidebar"] {
#         background: linear-gradient(180deg, #f4f7ff, #e4ecff);
#         border-right: 1px solid #c7d2fe;
#     }
#     section[data-testid="stSidebar"] .sidebar-inner {
#         padding-top: 8px;
#     }
#     .sidebar-title {
#         font-size: 22px;
#         font-weight: 800;
#         color: #0052cc;
#         margin-bottom: 12px;
#         display: flex;
#         align-items: center;
#         gap: 8px;
#     }
#     .sidebar-title span.icon {
#         font-size: 22px;
#     }

#     .sidebar-clear {
#         width: 100%;
#         border-radius: 999px !important;
#         font-weight: 600 !important;
#     }

#     .sidebar-expander > div {
#         border-radius: 12px !important;
#         border: 1px solid #cbd5e1 !important;
#         background: #f8fafc !important;
#     }
#     </style>
#     """,
#     unsafe_allow_html=True,
# )

# # =======================
# # Sidebar: Chat History + Clear Button
# # =======================
# with st.sidebar:
#     st.markdown("<div class='sidebar-inner'>", unsafe_allow_html=True)

#     st.markdown(
#         "<div class='sidebar-title'><span class='icon'>💬</span>"
#         "<span>Chat History</span></div>",
#         unsafe_allow_html=True,
#     )

#     clear_btn = st.button("🗑️ Clear Chat", use_container_width=True)
#     if clear_btn:
#         st.session_state.chat_history = []
#         st.session_state.messages = []
#         st.session_state.last_sources = []
#         st.success("Chat cleared.")

#     if st.session_state.messages:
#         for i, msg in enumerate(st.session_state.messages, start=1):
#             query_preview = msg["query"][:42] + "..." if len(msg["query"]) > 42 else msg["query"]
#             with st.expander(f"Q{i}: {query_preview}", icon="💡"):
#                 st.markdown(msg["answer"])
#     else:
#         st.info("No chat yet. Ask your first question!")

#     st.markdown("</div>", unsafe_allow_html=True)

# # =======================
# # Hero header
# # =======================
# st.markdown(
#     """
#     <div class="hero-card">
#         <div class="hero-title">RESEARCH-AI</div>
#         <div class="hero-subtitle">
#             Your AI-powered companion for exploring research papers, querying embeddings, and generating summaries.
#         </div>
#     </div>
#     """,
#     unsafe_allow_html=True,
# )

# # =======================
# # Query panel
# # =======================
# st.markdown('<div class="panel">', unsafe_allow_html=True)

# col1, col2 = st.columns([3.5, 1])
# with col1:
#     query = st.text_input(
#         "🔍 Enter your research question:",
#         placeholder="e.g. How can holonomic quantum gates be improved under environmental noise?",
#     )
# with col2:
#     show_debug = st.checkbox("Show retrieved context", value=False)

# with st.expander("🔎 Filters (optional)"):
#     author_filter = st.text_input("Filter by author", placeholder="e.g. Koichi Fujii")
#     category_filter = st.text_input("Filter by category", placeholder="e.g. Quantum Physics")
#     year_filter = st.text_input("Filter by year", placeholder="e.g. 2021")

# run_col, _ = st.columns([1, 3])
# with run_col:
#     run_query = st.button("Run RAG Query")

# st.markdown("</div>", unsafe_allow_html=True)

# # =======================
# # Submit Button logic
# # =======================
# if run_query and query.strip():
#     st.session_state.chat_history.append({"role": "user", "content": query})

#     with st.spinner("🔎 Retrieving context and generating answer..."):
#         answer, sources = search_and_answer(
#             query,
#             chat_history=st.session_state.chat_history,
#             author=author_filter.strip() if author_filter else None,
#             category=category_filter.strip() if category_filter else None,
#             year=year_filter.strip() if year_filter else None,
#         )

#     st.session_state.chat_history.append({"role": "assistant", "content": answer})
#     st.session_state.last_sources = sources
#     st.session_state.messages.append(
#         {
#             "query": query,
#             "answer": answer,
#             "sources": sources,
#         }
#     )

# # =======================
# # Display conversation
# # =======================
# st.markdown(
#     "<div class='conversation-title'><span class='icon'>🧠</span>"
#     "<span>Conversation</span></div>",
#     unsafe_allow_html=True,
# )

# if st.session_state.messages:
#     for i, msg in enumerate(st.session_state.messages, start=1):
#         st.markdown(
#             f"<div class='q-bubble'>Q{i}: {msg['query']}</div>",
#             unsafe_allow_html=True,
#         )

#         if "No relevant documents" in msg["answer"] or "I cannot find" in msg["answer"]:
#             st.warning(
#                 "No relevant papers found for this query. Try rephrasing or asking about another topic."
#             )
#         else:
#             st.markdown(
#                 f"<div class='a-bubble'>{msg['answer']}</div>",
#                 unsafe_allow_html=True,
#             )

#         sources = msg.get("sources", [])
#         if sources:
#             with st.expander(f"📚 Sources for Q{i}"):
#                 for j, src in enumerate(sources, start=1):
#                     st.markdown(f"**[{j}] {src['title']}**")
#                     st.markdown(f"- **Authors:** {src['authors']}")
#                     st.markdown(f"- **Similarity Score:** `{src['score']:.4f}`")
#                     st.markdown(f"- **Index in FAISS:** `{src['index']}`")

#                 # Citation export
#                 citation_texts = []
#                 for src in sources:
#                     title = src.get("title", "Untitled")
#                     authors_val = src.get("authors", [])
#                     authors = (
#                         ", ".join(authors_val)
#                         if isinstance(authors_val, list)
#                         else str(authors_val)
#                     )
#                     citation = f"{authors} (arXiv). {title}."
#                     citation_texts.append(citation)
#                 full_citation_block = "\n".join(citation_texts)
#                 st.text_area(
#                     "📋 Exportable citations", value=full_citation_block, height=120
#                 )
#                 st.download_button(
#                     label="⬇️ Download citations",
#                     data=full_citation_block,
#                     file_name=f"citations_q{i}.txt",
#                     mime="text/plain",
#                     key=f"download_q{i}",
#                 )

#         # ===== Visual Analytics: Score Distribution =====
#         scores = [s["score"] for s in sources]
#         titles = [
#             s["title"][:40] + "..." if len(s["title"]) > 40 else s["title"]
#             for s in sources
#         ]

#         if scores and titles:
#             fig, ax = plt.subplots(figsize=(8, max(1, len(titles)) * 0.45))
#             ax.barh(titles, scores, color="skyblue")
#             ax.set_xlabel("Relevance Score")
#             ax.set_title("Score Distribution of Retrieved Papers")
#             ax.tick_params(axis="y", labelsize=9)
#             st.pyplot(fig)

#         if show_debug and sources:
#             st.markdown(f"**🧾 Retrieved Context for Q{i}**")
#             try:
#                 with open(
#                     "embeddings/paper_embeddings.json", "r", encoding="utf-8"
#                 ) as f:
#                     papers = json.load(f)
#                 context_blocks = []
#                 for k, src in enumerate(sources, start=1):
#                     idx = src["index"]
#                     if 0 <= idx < len(papers):
#                         paper = papers[idx]
#                         title = paper.get("title", "No Title")
#                         authors = paper.get("authors", "")
#                         content = (
#                             paper.get("chunk_text")
#                             or paper.get("text")
#                             or paper.get("abstract")
#                             or ""
#                         )
#                         block = (
#                             f"[{k}] Title: {title}\nAuthors: {authors}\nContent: {content}\n"
#                         )
#                         context_blocks.append(block)
#                 if context_blocks:
#                     st.text("\n\n".join(context_blocks[:3]))
#                 else:
#                     st.info("No context blocks available for these sources.")
#             except Exception as e:
#                 st.error(f"Could not load context: {e}")
# else:
#     st.info(
#         "Enter a question and click **Run RAG Query** to begin. "
#         "Your conversation will appear here as you ask questions."
#     )

# # =======================
# # Summarization UI
# # =======================
# st.markdown("### 📄 Paper Summarization")

# summarize_toggle = st.checkbox("Summarize a specific paper")

# if summarize_toggle:
#     try:
#         with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
#             papers = json.load(f)
#         titles = [p.get("title", "No Title") for p in papers[:50]]
#         selected_title = st.selectbox("Select a paper to summarize:", titles)

#         if st.button("Summarize Paper"):
#             with st.spinner("✍️ Generating summary..."):
#                 summary = summarize_paper_by_title(selected_title)
#             st.markdown("#### Summary")
#             st.markdown(summary)
#     except Exception as e:
#         st.error(f"Could not load papers for summarization: {e}")






















# import matplotlib.pyplot as plt
# import streamlit as st
# import json
# from rag_query import search_and_answer


# # =======================
# # Shared Dial (AzureOpenAI) client
# # =======================
# def get_dial_client():
#     """Create and return a Dial / AzureOpenAI client."""
#     from openai import AzureOpenAI

#     # ⚠️ For safety, consider moving the API key to an environment variable.
#     client = AzureOpenAI(
#         api_key="dial-8cgs24mz11f17skiwogufit8zum",
#         api_version="2024-02-01",
#         azure_endpoint="https://ai-proxy.lab.epam.com",
#     )
#     return client


# def summarize_paper_by_title(title):
#     """Find chunks matching the selected title and summarize them using Dial API."""
#     try:
#         with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
#             papers = json.load(f)
#     except Exception as e:
#         return f"❌ Failed to load embeddings: {e}"

#     matching_chunks = [
#         p.get("chunk_text") or p.get("text") or p.get("abstract") or p.get("title")
#         for p in papers
#         if p.get("title", "").strip() == title.strip()
#     ]
#     if not matching_chunks:
#         return "❌ No chunks found for the selected paper."

#     context = "\n\n".join(matching_chunks)
#     context = context[:3500]

#     client = get_dial_client()

#     messages = [
#         {
#             "role": "system",
#             "content": "You are a research assistant. Summarize the following paper content clearly and concisely.",
#         },
#         {
#             "role": "user",
#             "content": f"CONTENT:\n{context}\n\nPlease summarize this paper.",
#         },
#     ]

#     try:
#         resp = client.chat.completions.create(
#             model="gpt-4o-mini-2024-07-18",
#             messages=messages,
#             temperature=0.3,
#             max_tokens=600,
#         )
#         return resp.choices[0].message.content.strip()
#     except Exception as e:
#         return f"❌ Error during summarization: {e}"


# # =======================
# # Fallback answer when RAG finds no useful papers
# # =======================
# def answer_with_dial_fallback(query, chat_history=None):
#     """
#     Use Dial API to answer the user's question directly (no RAG),
#     e.g. when no relevant papers were found.
#     """
#     client = get_dial_client()

#     messages = [
#         {
#             "role": "system",
#             "content": (
#                 "You are a helpful research assistant. "
#                 "The retrieval system could not find relevant indexed papers for the user's question. "
#                 "Based on your general knowledge, give a clear, accurate explanation of the topic anyway. "
#                 "If appropriate, mention that the answer is based on general knowledge rather than specific retrieved papers."
#             ),
#         }
#     ]

#     # Optional: include previous conversation as context
#     if chat_history:
#         for turn in chat_history:
#             # chat_history already uses 'user' / 'assistant' roles
#             messages.append(
#                 {"role": turn["role"], "content": turn["content"]}
#             )

#     # The last message in chat_history is already the current user query,
#     # so we don't need to append it again.

#     try:
#         resp = client.chat.completions.create(
#             model="gpt-4o-mini-2024-07-18",
#             messages=messages,
#             temperature=0.4,
#             max_tokens=700,
#         )
#         return resp.choices[0].message.content.strip()
#     except Exception as e:
#         return f"❌ Error during fallback answering: {e}"


# # =======================
# # Streamlit UI Setup
# # =======================
# st.set_page_config(
#     page_title="RESEARCH-AI",
#     layout="wide",
#     initial_sidebar_state="expanded",
# )

# # =======================
# # Session state
# # =======================
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []
# if "last_sources" not in st.session_state:
#     st.session_state.last_sources = []
# if "messages" not in st.session_state:
#     st.session_state.messages = []


# # =======================
# # Global styling
# # =======================
# st.markdown(
#     """
#     <style>
#     :root {
#         --primary: #0052cc;
#         --primary-soft: #e6f0ff;
#         --accent: #ff7a59;
#         --bg-main: #edf3ff;
#     }

#     html, body {
#         font-family: "Segoe UI", system-ui, -apple-system, BlinkMacSystemFont, sans-serif;
#         background-color: var(--bg-main);
#     }

#     .block-container {
#         padding-top: 3.5rem;      /* enough room so hero is not cut */
#         padding-bottom: 3rem;
#         max-width: 1200px;
#     }

#     /* Hero header card */
#     .hero-card {
#         background: linear-gradient(120deg, #0052cc, #2d8cff);
#         border-radius: 18px;
#         padding: 22px 26px 18px 26px;
#         margin-top: 10px;
#         margin-bottom: 22px;
#         color: white;
#         box-shadow: 0 14px 35px rgba(0, 0, 0, 0.18);
#     }
#     .hero-title {
#         font-size: 34px;
#         font-weight: 800;
#         letter-spacing: 0.03em;
#         margin-bottom: 0px;
#     }
#     .hero-subtitle {
#         margin-top: 4px;
#         opacity: 0.9;
#         font-size: 16px;
#     }

#     /* Input panel */
#     .panel {
#         background: white;
#         border-radius: 16px;
#         padding: 18px 20px 16px 20px;
#         box-shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
#         margin-bottom: 16px;
#         border: 1px solid rgba(148, 163, 184, 0.18);
#     }

#     .stTextInput > div > input {
#         font-size: 15px;
#         padding: 0.6rem 0.75rem;
#         border-radius: 10px;
#         border: 1px solid #cbd5e1;
#         background-color: #f8fafc;
#     }

#     .stButton > button {
#         background: linear-gradient(120deg, #0052cc, #2d8cff);
#         color: white;
#         font-weight: 600;
#         border-radius: 999px;
#         padding: 0.55rem 1.65rem;
#         border: none;
#         box-shadow: 0 6px 12px rgba(37, 99, 235, 0.35);
#     }
#     .stButton > button:hover {
#         filter: brightness(1.03);
#         transform: translateY(-1px);
#         box-shadow: 0 10px 24px rgba(37, 99, 235, 0.35);
#     }

#     .stCheckbox > label {
#         font-size: 14px;
#     }

#     .stExpander > div > div {
#         background-color: #f8fafc;
#         border-radius: 10px;
#         border: 1px solid #e2e8f0;
#     }

#     /* Conversation header */
#     .conversation-title {
#         font-size: 24px;
#         font-weight: 800;
#         margin-top: 12px;
#         margin-bottom: 6px;
#         display: flex;
#         align-items: center;
#         gap: 8px;
#     }
#     .conversation-title span.icon {
#         font-size: 22px;
#     }

#     /* Chat bubbles */
#     .q-bubble {
#         background: white;
#         border-radius: 14px;
#         padding: 10px 14px;
#         border: 1px solid #cbd5e1;
#         margin-bottom: 4px;
#         font-weight: 600;
#     }
#     .a-bubble {
#         background: #f9fafb;
#         border-radius: 14px;
#         padding: 12px 14px;
#         border: 1px solid #e2e8f0;
#         margin-bottom: 10px;
#     }

#     /* Sidebar styling */
#     section[data-testid="stSidebar"] {
#         background: linear-gradient(180deg, #f4f7ff, #e4ecff);
#         border-right: 1px solid #c7d2fe;
#     }
#     section[data-testid="stSidebar"] .sidebar-inner {
#         padding-top: 8px;
#     }
#     .sidebar-title {
#         font-size: 22px;
#         font-weight: 800;
#         color: #0052cc;
#         margin-bottom: 12px;
#         display: flex;
#         align-items: center;
#         gap: 8px;
#     }
#     .sidebar-title span.icon {
#         font-size: 22px;
#     }

#     .sidebar-clear {
#         width: 100%;
#         border-radius: 999px !important;
#         font-weight: 600 !important;
#     }

#     .sidebar-expander > div {
#         border-radius: 12px !important;
#         border: 1px solid #cbd5e1 !important;
#         background: #f8fafc !important;
#     }
#     </style>
#     """,
#     unsafe_allow_html=True,
# )

# # =======================
# # Sidebar: Chat History + Clear Button
# # =======================
# with st.sidebar:
#     st.markdown("<div class='sidebar-inner'>", unsafe_allow_html=True)

#     st.markdown(
#         "<div class='sidebar-title'><span class='icon'>💬</span>"
#         "<span>Chat History</span></div>",
#         unsafe_allow_html=True,
#     )

#     clear_btn = st.button("🗑️ Clear Chat", use_container_width=True)
#     if clear_btn:
#         st.session_state.chat_history = []
#         st.session_state.messages = []
#         st.session_state.last_sources = []
#         st.success("Chat cleared.")

#     if st.session_state.messages:
#         for i, msg in enumerate(st.session_state.messages, start=1):
#             query_preview = (
#                 msg["query"][:42] + "..." if len(msg["query"]) > 42 else msg["query"]
#             )
#             with st.expander(f"Q{i}: {query_preview}", icon="💡"):
#                 st.markdown(msg["answer"])
#     else:
#         st.info("No chat yet. Ask your first question!")

#     st.markdown("</div>", unsafe_allow_html=True)

# # =======================
# # Hero header
# # =======================
# st.markdown(
#     """
#     <div class="hero-card">
#         <div class="hero-title">RESEARCH-AI</div>
#         <div class="hero-subtitle">
#             Your AI-powered companion for exploring research papers, querying embeddings, and generating summaries.
#         </div>
#     </div>
#     """,
#     unsafe_allow_html=True,
# )

# # =======================
# # Query panel
# # =======================
# st.markdown('<div class="panel">', unsafe_allow_html=True)

# col1, col2 = st.columns([3.5, 1])
# with col1:
#     query = st.text_input(
#         "🔍 Enter your research question:",
#         placeholder="e.g. How can holonomic quantum gates be improved under environmental noise?",
#     )
# with col2:
#     show_debug = st.checkbox("Show retrieved context", value=False)

# with st.expander("🔎 Filters (optional)"):
#     author_filter = st.text_input("Filter by author", placeholder="e.g. Koichi Fujii")
#     category_filter = st.text_input("Filter by category", placeholder="e.g. Quantum Physics")
#     year_filter = st.text_input("Filter by year", placeholder="e.g. 2021")

# run_col, _ = st.columns([1, 3])
# with run_col:
#     run_query = st.button("Run RAG Query")

# st.markdown("</div>", unsafe_allow_html=True)

# # =======================
# # Submit Button logic
# # =======================
# if run_query and query.strip():
#     # Add user turn to chat history
#     st.session_state.chat_history.append({"role": "user", "content": query})

#     # First try RAG
#     with st.spinner("🔎 Retrieving context and generating answer..."):
#         answer, sources = search_and_answer(
#             query,
#             chat_history=st.session_state.chat_history,
#             author=author_filter.strip() if author_filter else None,
#             category=category_filter.strip() if category_filter else None,
#             year=year_filter.strip() if year_filter else None,
#         )

#     # ----- Fallback: if RAG found nothing useful, call Dial directly -----
#     if (
#         not sources
#         or ("No relevant documents" in answer)
#         or ("No relevant papers" in answer)
#         or ("I cannot find" in answer)
#     ):
#         fallback_answer = answer_with_dial_fallback(query, st.session_state.chat_history)
#         answer = (
#             fallback_answer
#             + "\n\n_(Note: I couldn't find relevant indexed papers for this, "
#               "so this explanation is based on general knowledge.)_"
#         )
#         sources = []  # no papers to show

#     # Save assistant turn
#     st.session_state.chat_history.append({"role": "assistant", "content": answer})
#     st.session_state.last_sources = sources
#     st.session_state.messages.append(
#         {
#             "query": query,
#             "answer": answer,
#             "sources": sources,
#         }
#     )

# # =======================
# # Display conversation
# # =======================
# st.markdown(
#     "<div class='conversation-title'><span class='icon'>🧠</span>"
#     "<span>Conversation</span></div>",
#     unsafe_allow_html=True,
# )

# if st.session_state.messages:
#     for i, msg in enumerate(st.session_state.messages, start=1):
#         st.markdown(
#             f"<div class='q-bubble'>Q{i}: {msg['query']}</div>",
#             unsafe_allow_html=True,
#         )

#         st.markdown(
#             f"<div class='a-bubble'>{msg['answer']}</div>",
#             unsafe_allow_html=True,
#         )

#         sources = msg.get("sources", [])
#         if sources:
#             with st.expander(f"📚 Sources for Q{i}"):
#                 for j, src in enumerate(sources, start=1):
#                     st.markdown(f"**[{j}] {src['title']}**")
#                     st.markdown(f"- **Authors:** {src['authors']}")
#                     st.markdown(f"- **Similarity Score:** `{src['score']:.4f}`")
#                     st.markdown(f"- **Index in FAISS:** `{src['index']}`")

#                 # Citation export
#                 citation_texts = []
#                 for src in sources:
#                     title = src.get("title", "Untitled")
#                     authors_val = src.get("authors", [])
#                     authors = (
#                         ", ".join(authors_val)
#                         if isinstance(authors_val, list)
#                         else str(authors_val)
#                     )
#                     citation = f"{authors} (arXiv). {title}."
#                     citation_texts.append(citation)
#                 full_citation_block = "\n".join(citation_texts)
#                 st.text_area(
#                     "📋 Exportable citations", value=full_citation_block, height=120
#                 )
#                 st.download_button(
#                     label="⬇️ Download citations",
#                     data=full_citation_block,
#                     file_name=f"citations_q{i}.txt",
#                     mime="text/plain",
#                     key=f"download_q{i}",
#                 )

#         # ===== Visual Analytics: Score Distribution =====
#         scores = [s["score"] for s in sources]
#         titles = [
#             s["title"][:40] + "..." if len(s["title"]) > 40 else s["title"]
#             for s in sources
#         ]

#         if scores and titles:
#             fig, ax = plt.subplots(figsize=(8, max(1, len(titles)) * 0.45))
#             ax.barh(titles, scores, color="skyblue")
#             ax.set_xlabel("Relevance Score")
#             ax.set_title("Score Distribution of Retrieved Papers")
#             ax.tick_params(axis="y", labelsize=9)
#             st.pyplot(fig)

#         if show_debug and sources:
#             st.markdown(f"**🧾 Retrieved Context for Q{i}**")
#             try:
#                 with open(
#                     "embeddings/paper_embeddings.json", "r", encoding="utf-8"
#                 ) as f:
#                     papers = json.load(f)
#                 context_blocks = []
#                 for k, src in enumerate(sources, start=1):
#                     idx = src["index"]
#                     if 0 <= idx < len(papers):
#                         paper = papers[idx]
#                         title = paper.get("title", "No Title")
#                         authors = paper.get("authors", "")
#                         content = (
#                             paper.get("chunk_text")
#                             or paper.get("text")
#                             or paper.get("abstract")
#                             or ""
#                         )
#                         block = (
#                             f"[{k}] Title: {title}\nAuthors: {authors}\nContent: {content}\n"
#                         )
#                         context_blocks.append(block)
#                 if context_blocks:
#                     st.text("\n\n".join(context_blocks[:3]))
#                 else:
#                     st.info("No context blocks available for these sources.")
#             except Exception as e:
#                 st.error(f"Could not load context: {e}")
# else:
#     st.info(
#         "Enter a question and click **Run RAG Query** to begin. "
#         "Your conversation will appear here as you ask questions."
#     )

# # =======================
# # Summarization UI
# # =======================
# st.markdown("### 📄 Paper Summarization")

# summarize_toggle = st.checkbox("Summarize a specific paper")

# if summarize_toggle:
#     try:
#         with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
#             papers = json.load(f)
#         titles = [p.get("title", "No Title") for p in papers[:50]]
#         selected_title = st.selectbox("Select a paper to summarize:", titles)

#         if st.button("Summarize Paper"):
#             with st.spinner("✍️ Generating summary..."):
#                 summary = summarize_paper_by_title(selected_title)
#             st.markdown("#### Summary")
#             st.markdown(summary)
#     except Exception as e:
#         st.error(f"Could not load papers for summarization: {e}")











# import matplotlib.pyplot as plt
# import streamlit as st
# import json
# import requests  # NEW: to call FastAPI backend
# from rag_query import search_and_answer  # still imported but no longer used for RAG calls


# # =======================
# # Shared Dial (AzureOpenAI) client
# # =======================
# def get_dial_client():
#     """Create and return a Dial / AzureOpenAI client."""
#     from openai import AzureOpenAI

#     # ⚠️ For safety, consider moving the API key to an environment variable.
#     client = AzureOpenAI(
#         api_key="dial-8cgs24mz11f17skiwogufit8zum",
#         api_version="2024-02-01",
#         azure_endpoint="https://ai-proxy.lab.epam.com",
#     )
#     return client


# def summarize_paper_by_title(title):
#     """Find chunks matching the selected title and summarize them using Dial API."""
#     try:
#         with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
#             papers = json.load(f)
#     except Exception as e:
#         return f"❌ Failed to load embeddings: {e}"

#     matching_chunks = [
#         p.get("chunk_text") or p.get("text") or p.get("abstract") or p.get("title")
#         for p in papers
#         if p.get("title", "").strip() == title.strip()
#     ]
#     if not matching_chunks:
#         return "❌ No chunks found for the selected paper."

#     context = "\n\n".join(matching_chunks)
#     context = context[:3500]

#     client = get_dial_client()

#     messages = [
#         {
#             "role": "system",
#             "content": "You are a research assistant. Summarize the following paper content clearly and concisely.",
#         },
#         {
#             "role": "user",
#             "content": f"CONTENT:\n{context}\n\nPlease summarize this paper.",
#         },
#     ]

#     try:
#         resp = client.chat.completions.create(
#             model="gpt-4o-mini-2024-07-18",
#             messages=messages,
#             temperature=0.3,
#             max_tokens=600,
#         )
#         return resp.choices[0].message.content.strip()
#     except Exception as e:
#         return f"❌ Error during summarization: {e}"


# # =======================
# # Fallback answer when RAG finds no useful papers
# # =======================
# def answer_with_dial_fallback(query, chat_history=None):
#     """
#     Use Dial API to answer the user's question directly (no RAG),
#     e.g. when no relevant papers were found.
#     """
#     client = get_dial_client()

#     messages = [
#         {
#             "role": "system",
#             "content": (
#                 "You are a helpful research assistant. "
#                 "The retrieval system could not find relevant indexed papers for the user's question. "
#                 "Based on your general knowledge, give a clear, accurate explanation of the topic anyway. "
#                 "If appropriate, mention that the answer is based on general knowledge rather than specific retrieved papers."
#             ),
#         }
#     ]

#     # Optional: include previous conversation as context
#     if chat_history:
#         for turn in chat_history:
#             messages.append(
#                 {"role": turn["role"], "content": turn["content"]}
#             )

#     try:
#         resp = client.chat.completions.create(
#             model="gpt-4o-mini-2024-07-18",
#             messages=messages,
#             temperature=0.4,
#             max_tokens=700,
#         )
#         return resp.choices[0].message.content.strip()
#     except Exception as e:
#         return f"❌ Error during fallback answering: {e}"


# # =======================
# # Streamlit UI Setup
# # =======================
# st.set_page_config(
#     page_title="RESEARCH-AI",
#     layout="wide",
#     initial_sidebar_state="expanded",
# )

# # =======================
# # Session state
# # =======================
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []
# if "last_sources" not in st.session_state:
#     st.session_state.last_sources = []
# if "messages" not in st.session_state:
#     st.session_state.messages = []


# # =======================
# # Global styling
# # =======================
# st.markdown(
#     """
#     <style>
#     :root {
#         --primary: #0052cc;
#         --primary-soft: #e6f0ff;
#         --accent: #ff7a59;
#         --bg-main: #edf3ff;
#     }

#     html, body {
#         font-family: "Segoe UI", system-ui, -apple-system, BlinkMacSystemFont, sans-serif;
#         background-color: var(--bg-main);
#     }

#     .block-container {
#         padding-top: 3.5rem;      /* enough room so hero is not cut */
#         padding-bottom: 3rem;
#         max-width: 1200px;
#     }

#     /* Hero header card */
#     .hero-card {
#         background: linear-gradient(120deg, #0052cc, #2d8cff);
#         border-radius: 18px;
#         padding: 22px 26px 18px 26px;
#         margin-top: 10px;
#         margin-bottom: 22px;
#         color: white;
#         box-shadow: 0 14px 35px rgba(0, 0, 0, 0.18);
#     }
#     .hero-title {
#         font-size: 34px;
#         font-weight: 800;
#         letter-spacing: 0.03em;
#         margin-bottom: 0px;
#     }
#     .hero-subtitle {
#         margin-top: 4px;
#         opacity: 0.9;
#         font-size: 16px;
#     }

#     /* Input panel */
#     .panel {
#         background: white;
#         border-radius: 16px;
#         padding: 18px 20px 16px 20px;
#         box-shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
#         margin-bottom: 16px;
#         border: 1px solid rgba(148, 163, 184, 0.18);
#     }

#     .stTextInput > div > input {
#         font-size: 15px;
#         padding: 0.6rem 0.75rem;
#         border-radius: 10px;
#         border: 1px solid #cbd5e1;
#         background-color: #f8fafc;
#     }

#     .stButton > button {
#         background: linear-gradient(120deg, #0052cc, #2d8cff);
#         color: white;
#         font-weight: 600;
#         border-radius: 999px;
#         padding: 0.55rem 1.65rem;
#         border: none;
#         box-shadow: 0 6px 12px rgba(37, 99, 235, 0.35);
#     }
#     .stButton > button:hover {
#         filter: brightness(1.03);
#         transform: translateY(-1px);
#         box-shadow: 0 10px 24px rgba(37, 99, 235, 0.35);
#     }

#     .stCheckbox > label {
#         font-size: 14px;
#     }

#     .stExpander > div > div {
#         background-color: #f8fafc;
#         border-radius: 10px;
#         border: 1px solid #e2e8f0;
#     }

#     /* Conversation header */
#     .conversation-title {
#         font-size: 24px;
#         font-weight: 800;
#         margin-top: 12px;
#         margin-bottom: 6px;
#         display: flex;
#         align-items: center;
#         gap: 8px;
#     }
#     .conversation-title span.icon {
#         font-size: 22px;
#     }

#     /* Chat bubbles */
#     .q-bubble {
#         background: white;
#         border-radius: 14px;
#         padding: 10px 14px;
#         border: 1px solid #cbd5e1;
#         margin-bottom: 4px;
#         font-weight: 600;
#     }
#     .a-bubble {
#         background: #f9fafb;
#         border-radius: 14px;
#         padding: 12px 14px;
#         border: 1px solid #e2e8f0;
#         margin-bottom: 10px;
#     }

#     /* Sidebar styling */
#     section[data-testid="stSidebar"] {
#         background: linear-gradient(180deg, #f4f7ff, #e4ecff);
#         border-right: 1px solid #c7d2fe;
#     }
#     section[data-testid="stSidebar"] .sidebar-inner {
#         padding-top: 8px;
#     }
#     .sidebar-title {
#         font-size: 22px;
#         font-weight: 800;
#         color: #0052cc;
#         margin-bottom: 12px;
#         display: flex;
#         align-items: center;
#         gap: 8px;
#     }
#     .sidebar-title span.icon {
#         font-size: 22px;
#     }

#     .sidebar-clear {
#         width: 100%;
#         border-radius: 999px !important;
#         font-weight: 600 !important;
#     }

#     .sidebar-expander > div {
#         border-radius: 12px !important;
#         border: 1px solid #cbd5e1 !important;
#         background: #f8fafc !important;
#     }
#     </style>
#     """,
#     unsafe_allow_html=True,
# )

# # =======================
# # Sidebar: Chat History + Clear Button
# # =======================
# with st.sidebar:
#     st.markdown("<div class='sidebar-inner'>", unsafe_allow_html=True)

#     st.markdown(
#         "<div class='sidebar-title'><span class='icon'>💬</span>"
#         "<span>Chat History</span></div>",
#         unsafe_allow_html=True,
#     )

#     clear_btn = st.button("🗑️ Clear Chat", use_container_width=True)
#     if clear_btn:
#         st.session_state.chat_history = []
#         st.session_state.messages = []
#         st.session_state.last_sources = []
#         st.success("Chat cleared.")

#     if st.session_state.messages:
#         for i, msg in enumerate(st.session_state.messages, start=1):
#             query_preview = (
#                 msg["query"][:42] + "..." if len(msg["query"]) > 42 else msg["query"]
#             )
#             with st.expander(f"Q{i}: {query_preview}", icon="💡"):
#                 st.markdown(msg["answer"])
#     else:
#         st.info("No chat yet. Ask your first question!")

#     st.markdown("</div>", unsafe_allow_html=True)

# # =======================
# # Hero header
# # =======================
# st.markdown(
#     """
#     <div class="hero-card">
#         <div class="hero-title">RESEARCH-AI</div>
#         <div class="hero-subtitle">
#             Your AI-powered companion for exploring research papers, querying embeddings, and generating summaries.
#         </div>
#     </div>
#     """,
#     unsafe_allow_html=True,
# )

# # =======================
# # Query panel
# # =======================
# st.markdown('<div class="panel">', unsafe_allow_html=True)

# col1, col2 = st.columns([3.5, 1])
# with col1:
#     query = st.text_input(
#         "🔍 Enter your research question:",
#         placeholder="e.g. How can holonomic quantum gates be improved under environmental noise?",
#     )
# with col2:
#     show_debug = st.checkbox("Show retrieved context", value=False)

# with st.expander("🔎 Filters (optional)"):
#     author_filter = st.text_input("Filter by author", placeholder="e.g. Koichi Fujii")
#     category_filter = st.text_input("Filter by category", placeholder="e.g. Quantum Physics")
#     year_filter = st.text_input("Filter by year", placeholder="e.g. 2021")

# run_col, _ = st.columns([1, 3])
# with run_col:
#     run_query = st.button("Run RAG Query")

# st.markdown("</div>", unsafe_allow_html=True)

# # =======================
# # Submit Button logic (NOW CALLS FASTAPI)
# # =======================
# BACKEND_URL = "http://127.0.0.1:8000"  # local FastAPI

# if run_query and query.strip():
#     # Add user turn to chat history (used for Dial fallback and can be sent to backend)
#     st.session_state.chat_history.append({"role": "user", "content": query})

#     with st.spinner("🔎 Retrieving context and generating answer (via FastAPI backend)..."):
#         try:
#             payload = {
#                 "query": query,
#                 "chat_history": st.session_state.chat_history,
#                 "author": author_filter or None,
#                 "category": category_filter or None,
#                 "year": year_filter or None,
#             }

#             response = requests.post(f"{BACKEND_URL}/rag_query", json=payload, timeout=60)

#             if response.status_code != 200:
#                 answer = f"❌ Backend error {response.status_code}: {response.text}"
#                 sources = []
#             else:
#                 data = response.json()
#                 answer = data.get("answer", "No answer returned from backend.")
#                 sources = data.get("sources", [])
#         except Exception as e:
#             answer = f"❌ Error calling FastAPI backend: {e}"
#             sources = []

#     # ----- Fallback: if RAG found nothing useful, call Dial directly -----
#     if (
#         not sources
#         or ("No relevant documents" in answer)
#         or ("No relevant papers" in answer)
#         or ("I cannot find" in answer)
#     ):
#         fallback_answer = answer_with_dial_fallback(query, st.session_state.chat_history)
#         answer = (
#             fallback_answer
#             + "\n\n_(Note: I couldn't find relevant indexed papers for this, "
#               "so this explanation is based on general knowledge.)_"
#         )
#         sources = []  # no papers to show

#     # Save assistant turn
#     st.session_state.chat_history.append({"role": "assistant", "content": answer})
#     st.session_state.last_sources = sources
#     st.session_state.messages.append(
#         {
#             "query": query,
#             "answer": answer,
#             "sources": sources,
#         }
#     )

# # =======================
# # Display conversation
# # =======================
# st.markdown(
#     "<div class='conversation-title'><span class='icon'>🧠</span>"
#     "<span>Conversation</span></div>",
#     unsafe_allow_html=True,
# )

# if st.session_state.messages:
#     for i, msg in enumerate(st.session_state.messages, start=1):
#         st.markdown(
#             f"<div class='q-bubble'>Q{i}: {msg['query']}</div>",
#             unsafe_allow_html=True,
#         )

#         st.markdown(
#             f"<div class='a-bubble'>{msg['answer']}</div>",
#             unsafe_allow_html=True,
#         )

#         sources = msg.get("sources", [])
#         if sources:
#             with st.expander(f"📚 Sources for Q{i}"):
#                 for j, src in enumerate(sources, start=1):
#                     st.markdown(f"**[{j}] {src['title']}**")
#                     st.markdown(f"- **Authors:** {src['authors']}")
#                     st.markdown(f"- **Similarity Score:** `{src['score']:.4f}`")
#                     st.markdown(f"- **Index in FAISS:** `{src['index']}`")

#                 # Citation export
#                 citation_texts = []
#                 for src in sources:
#                     title = src.get("title", "Untitled")
#                     authors_val = src.get("authors", [])
#                     authors = (
#                         ", ".join(authors_val)
#                         if isinstance(authors_val, list)
#                         else str(authors_val)
#                     )
#                     citation = f"{authors} (arXiv). {title}."
#                     citation_texts.append(citation)
#                 full_citation_block = "\n".join(citation_texts)
#                 st.text_area(
#                     "📋 Exportable citations", value=full_citation_block, height=120
#                 )
#                 st.download_button(
#                     label="⬇️ Download citations",
#                     data=full_citation_block,
#                     file_name=f"citations_q{i}.txt",
#                     mime="text/plain",
#                     key=f"download_q{i}",
#                 )

#         # ===== Visual Analytics: Score Distribution =====
#         scores = [s["score"] for s in sources]
#         titles = [
#             s["title"][:40] + "..." if len(s["title"]) > 40 else s["title"]
#             for s in sources
#         ]

#         if scores and titles:
#             fig, ax = plt.subplots(figsize=(8, max(1, len(titles)) * 0.45))
#             ax.barh(titles, scores, color="skyblue")
#             ax.set_xlabel("Relevance Score")
#             ax.set_title("Score Distribution of Retrieved Papers")
#             ax.tick_params(axis="y", labelsize=9)
#             st.pyplot(fig)

#         if show_debug and sources:
#             st.markdown(f"**🧾 Retrieved Context for Q{i}**")
#             try:
#                 with open(
#                     "embeddings/paper_embeddings.json", "r", encoding="utf-8"
#                 ) as f:
#                     papers = json.load(f)
#                 context_blocks = []
#                 for k, src in enumerate(sources, start=1):
#                     idx = src["index"]
#                     if 0 <= idx < len(papers):
#                         paper = papers[idx]
#                         title = paper.get("title", "No Title")
#                         authors = paper.get("authors", "")
#                         content = (
#                             paper.get("chunk_text")
#                             or paper.get("text")
#                             or paper.get("abstract")
#                             or ""
#                         )
#                         block = (
#                             f"[{k}] Title: {title}\nAuthors: {authors}\nContent: {content}\n"
#                         )
#                         context_blocks.append(block)
#                 if context_blocks:
#                     st.text("\n\n".join(context_blocks[:3]))
#                 else:
#                     st.info("No context blocks available for these sources.")
#             except Exception as e:
#                 st.error(f"Could not load context: {e}")
# else:
#     st.info(
#         "Enter a question and click **Run RAG Query** to begin. "
#         "Your conversation will appear here as you ask questions."
#     )

# # =======================
# # Summarization UI
# # =======================
# st.markdown("### 📄 Paper Summarization")

# summarize_toggle = st.checkbox("Summarize a specific paper")

# if summarize_toggle:
#     try:
#         with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
#             papers = json.load(f)
#         titles = [p.get("title", "No Title") for p in papers[:50]]
#         selected_title = st.selectbox("Select a paper to summarize:", titles)

#         if st.button("Summarize Paper"):
#             with st.spinner("✍️ Generating summary..."):
#                 summary = summarize_paper_by_title(selected_title)
#             st.markdown("#### Summary")
#             st.markdown(summary)
#     except Exception as e:
#         st.error(f"Could not load papers for summarization: {e}")









# import matplotlib.pyplot as plt
# import streamlit as st
# import json
# import requests  # NEW: to call FastAPI backend
# from rag_query import search_and_answer  # still imported but no longer used for RAG calls


# # =======================
# # Shared Dial (AzureOpenAI) client
# # =======================
# def get_dial_client():
#     """Create and return a Dial / AzureOpenAI client."""
#     from openai import AzureOpenAI

#     # ⚠️ For safety, consider moving the API key to an environment variable.
#     client = AzureOpenAI(
#         api_key="dial-8cgs24mz11f17skiwogufit8zum",
#         api_version="2024-02-01",
#         azure_endpoint="https://ai-proxy.lab.epam.com",
#     )
#     return client


# def summarize_paper_by_title(title):
#     """Find chunks matching the selected title and summarize them using Dial API."""
#     try:
#         with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
#             papers = json.load(f)
#     except Exception as e:
#         return f"❌ Failed to load embeddings: {e}"

#     matching_chunks = [
#         p.get("chunk_text") or p.get("text") or p.get("abstract") or p.get("title")
#         for p in papers
#         if p.get("title", "").strip() == title.strip()
#     ]
#     if not matching_chunks:
#         return "❌ No chunks found for the selected paper."

#     context = "\n\n".join(matching_chunks)
#     context = context[:3500]

#     client = get_dial_client()

#     messages = [
#         {
#             "role": "system",
#             "content": "You are a research assistant. Summarize the following paper content clearly and concisely.",
#         },
#         {
#             "role": "user",
#             "content": f"CONTENT:\n{context}\n\nPlease summarize this paper.",
#         },
#     ]

#     try:
#         resp = client.chat.completions.create(
#             model="gpt-4o-mini-2024-07-18",
#             messages=messages,
#             temperature=0.3,
#             max_tokens=600,
#         )
#         return resp.choices[0].message.content.strip()
#     except Exception as e:
#         return f"❌ Error during summarization: {e}"


# # =======================
# # Fallback answer when RAG finds no useful papers
# # =======================
# def answer_with_dial_fallback(query, chat_history=None):
#     """
#     Use Dial API to answer the user's question directly (no RAG),
#     e.g. when no relevant papers were found.
#     """
#     client = get_dial_client()

#     messages = [
#         {
#             "role": "system",
#             "content": (
#                 "You are a helpful research assistant. "
#                 "The retrieval system could not find relevant indexed papers for the user's question. "
#                 "Based on your general knowledge, give a clear, accurate explanation of the topic anyway. "
#                 "If appropriate, mention that the answer is based on general knowledge rather than specific retrieved papers."
#             ),
#         }
#     ]

#     # Optional: include previous conversation as context
#     if chat_history:
#         for turn in chat_history:
#             messages.append(
#                 {"role": turn["role"], "content": turn["content"]}
#             )

#     try:
#         resp = client.chat.completions.create(
#             model="gpt-4o-mini-2024-07-18",
#             messages=messages,
#             temperature=0.4,
#             max_tokens=700,
#         )
#         return resp.choices[0].message.content.strip()
#     except Exception as e:
#         return f"❌ Error during fallback answering: {e}"


# # =======================
# # Streamlit UI Setup
# # =======================
# st.set_page_config(
#     page_title="RESEARCH-AI",
#     layout="wide",
#     initial_sidebar_state="expanded",
# )

# # =======================
# # Session state
# # =======================
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []
# if "last_sources" not in st.session_state:
#     st.session_state.last_sources = []
# if "messages" not in st.session_state:
#     st.session_state.messages = []


# # =======================
# # Global styling
# # =======================
# st.markdown(
#     """
#     <style>
#     :root {
#         --primary: #0052cc;
#         --primary-soft: #e6f0ff;
#         --accent: #ff7a59;
#         --bg-main: #edf3ff;
#     }

#     html, body {
#         font-family: "Segoe UI", system-ui, -apple-system, BlinkMacSystemFont, sans-serif;
#         background-color: var(--bg-main);
#     }

#     .block-container {
#         padding-top: 3.5rem;      /* enough room so hero is not cut */
#         padding-bottom: 3rem;
#         max-width: 1200px;
#     }

#     /* Hero header card */
#     .hero-card {
#         background: linear-gradient(120deg, #0052cc, #2d8cff);
#         border-radius: 18px;
#         padding: 22px 26px 18px 26px;
#         margin-top: 10px;
#         margin-bottom: 22px;
#         color: white;
#         box-shadow: 0 14px 35px rgba(0, 0, 0, 0.18);
#     }
#     .hero-title {
#         font-size: 34px;
#         font-weight: 800;
#         letter-spacing: 0.03em;
#         margin-bottom: 0px;
#     }
#     .hero-subtitle {
#         margin-top: 4px;
#         opacity: 0.9;
#         font-size: 16px;
#     }

#     /* Input panel */
#     .panel {
#         background: white;
#         border-radius: 16px;
#         padding: 18px 20px 16px 20px;
#         box-shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
#         margin-bottom: 16px;
#         border: 1px solid rgba(148, 163, 184, 0.18);
#     }

#     .stTextInput > div > input {
#         font-size: 15px;
#         padding: 0.6rem 0.75rem;
#         border-radius: 10px;
#         border: 1px solid #cbd5e1;
#         background-color: #f8fafc;
#     }

#     .stButton > button {
#         background: linear-gradient(120deg, #0052cc, #2d8cff);
#         color: white;
#         font-weight: 600;
#         border-radius: 999px;
#         padding: 0.55rem 1.65rem;
#         border: none;
#         box-shadow: 0 6px 12px rgba(37, 99, 235, 0.35);
#     }
#     .stButton > button:hover {
#         filter: brightness(1.03);
#         transform: translateY(-1px);
#         box-shadow: 0 10px 24px rgba(37, 99, 235, 0.35);
#     }

#     .stCheckbox > label {
#         font-size: 14px;
#     }

#     .stExpander > div > div {
#         background-color: #f8fafc;
#         border-radius: 10px;
#         border: 1px solid #e2e8f0;
#     }

#     /* Conversation header */
#     .conversation-title {
#         font-size: 24px;
#         font-weight: 800;
#         margin-top: 12px;
#         margin-bottom: 6px;
#         display: flex;
#         align-items: center;
#         gap: 8px;
#     }
#     .conversation-title span.icon {
#         font-size: 22px;
#     }

#     /* Chat bubbles */
#     .q-bubble {
#         background: white;
#         border-radius: 14px;
#         padding: 10px 14px;
#         border: 1px solid #cbd5e1;
#         margin-bottom: 4px;
#         font-weight: 600;
#     }
#     .a-bubble {
#         background: #f9fafb;
#         border-radius: 14px;
#         padding: 12px 14px;
#         border: 1px solid #e2e8f0;
#         margin-bottom: 10px;
#     }

#     /* Sidebar styling */
#     section[data-testid="stSidebar"] {
#         background: linear-gradient(180deg, #f4f7ff, #e4ecff);
#         border-right: 1px solid #c7d2fe;
#     }
#     section[data-testid="stSidebar"] .sidebar-inner {
#         padding-top: 8px;
#     }
#     .sidebar-title {
#         font-size: 22px;
#         font-weight: 800;
#         color: #0052cc;
#         margin-bottom: 12px;
#         display: flex;
#         align-items: center;
#         gap: 8px;
#     }
#     .sidebar-title span.icon {
#         font-size: 22px;
#     }

#     .sidebar-clear {
#         width: 100%;
#         border-radius: 999px !important;
#         font-weight: 600 !important;
#     }

#     .sidebar-expander > div {
#         border-radius: 12px !important;
#         border: 1px solid #cbd5e1 !important;
#         background: #f8fafc !important;
#     }
#     </style>
#     """,
#     unsafe_allow_html=True,
# )

# # =======================
# # Sidebar: Chat History + Clear Button
# # =======================
# with st.sidebar:
#     st.markdown("<div class='sidebar-inner'>", unsafe_allow_html=True)

#     st.markdown(
#         "<div class='sidebar-title'><span class='icon'>💬</span>"
#         "<span>Chat History</span></div>",
#         unsafe_allow_html=True,
#     )

#     clear_btn = st.button("🗑️ Clear Chat", use_container_width=True)
#     if clear_btn:
#         st.session_state.chat_history = []
#         st.session_state.messages = []
#         st.session_state.last_sources = []
#         st.success("Chat cleared.")

#     if st.session_state.messages:
#         for i, msg in enumerate(st.session_state.messages, start=1):
#             query_preview = (
#                 msg["query"][:42] + "..." if len(msg["query"]) > 42 else msg["query"]
#             )
#             with st.expander(f"Q{i}: {query_preview}", icon="💡"):
#                 st.markdown(msg["answer"])
#     else:
#         st.info("No chat yet. Ask your first question!")

#     st.markdown("</div>", unsafe_allow_html=True)

# # =======================
# # Hero header
# # =======================
# st.markdown(
#     """
#     <div class="hero-card">
#         <div class="hero-title">RESEARCH-AI</div>
#         <div class="hero-subtitle">
#             Your AI-powered companion for exploring research papers, querying embeddings, and generating summaries.
#         </div>
#     </div>
#     """,
#     unsafe_allow_html=True,
# )

# # =======================
# # Query panel
# # =======================
# st.markdown('<div class="panel">', unsafe_allow_html=True)

# col1, col2 = st.columns([3.5, 1])
# with col1:
#     query = st.text_input(
#         "🔍 Enter your research question:",
#         placeholder="e.g. How can holonomic quantum gates be improved under environmental noise?",
#     )
# with col2:
#     show_debug = st.checkbox("Show retrieved context", value=False)

# with st.expander("🔎 Filters (optional)"):
#     author_filter = st.text_input("Filter by author", placeholder="e.g. Koichi Fujii")
#     category_filter = st.text_input("Filter by category", placeholder="e.g. Quantum Physics")
#     year_filter = st.text_input("Filter by year", placeholder="e.g. 2021")

# run_col, _ = st.columns([1, 3])
# with run_col:
#     run_query = st.button("Run RAG Query")

# st.markdown("</div>", unsafe_allow_html=True)

# # =======================
# # Submit Button logic (NOW CALLS FASTAPI)
# # =======================
# BACKEND_URL = "http://127.0.0.1:8000"  # local FastAPI




# if run_query and query.strip():
#     # Add the raw user turn to chat history (for display + Dial fallback)
#     st.session_state.chat_history.append({"role": "user", "content": query})

#     # 🔥 Build an "effective" query that includes previous context
#     # This helps RAG understand follow-ups like "explain more" or "go deeper".
#     effective_query = query
#     if st.session_state.messages:
#         # Take the last assistant answer as context
#         last_answer = st.session_state.messages[-1]["answer"]
#         effective_query = (
#             "Previous assistant answer:\n"
#             + last_answer
#             + "\n\nUser follow-up question:\n"
#             + query
#         )

#     with st.spinner("🔎 Retrieving context and generating answer (via FastAPI backend)..."):
#         try:
#             payload = {
#                 # ⬅️ use effective_query instead of the raw query
#                 "query": effective_query,
#                 "chat_history": st.session_state.chat_history,
#                 "author": author_filter or None,
#                 "category": category_filter or None,
#                 "year": year_filter or None,
#             }

#             response = requests.post(f"{BACKEND_URL}/rag_query", json=payload, timeout=60)

#             if response.status_code != 200:
#                 answer = f"❌ Backend error {response.status_code}: {response.text}"
#                 sources = []
#             else:
#                 data = response.json()
#                 answer = data.get("answer", "No answer returned from backend.")
#                 sources = data.get("sources", [])
#         except Exception as e:
#             answer = f"❌ Error calling FastAPI backend: {e}"
#             sources = []

#     # ----- Fallback: if RAG found nothing useful, call Dial directly -----
#     if (
#         not sources
#         or ("No relevant documents" in answer)
#         or ("No relevant papers" in answer)
#         or ("I cannot find" in answer)
#     ):
#         fallback_answer = answer_with_dial_fallback(query, st.session_state.chat_history)
#         answer = (
#             fallback_answer
#             + "\n\n_(Note: I couldn't find relevant indexed papers for this, "
#               "so this explanation is based on general knowledge.)_"
#         )
#         sources = []  # no papers to show

#     # Save assistant turn
#     st.session_state.chat_history.append({"role": "assistant", "content": answer})
#     st.session_state.last_sources = sources
#     st.session_state.messages.append(
#         {
#             "query": query,
#             "answer": answer,
#             "sources": sources,
#         }
#     )

# # =======================
# # Display conversation
# # =======================
# st.markdown(
#     "<div class='conversation-title'><span class='icon'>🧠</span>"
#     "<span>Conversation</span></div>",
#     unsafe_allow_html=True,
# )

# if st.session_state.messages:
#     for i, msg in enumerate(st.session_state.messages, start=1):
#         st.markdown(
#             f"<div class='q-bubble'>Q{i}: {msg['query']}</div>",
#             unsafe_allow_html=True,
#         )

#         st.markdown(
#             f"<div class='a-bubble'>{msg['answer']}</div>",
#             unsafe_allow_html=True,
#         )

#         sources = msg.get("sources", [])
#         if sources:
#             with st.expander(f"📚 Sources for Q{i}"):
#                 for j, src in enumerate(sources, start=1):
#                     st.markdown(f"**[{j}] {src['title']}**")
#                     st.markdown(f"- **Authors:** {src['authors']}")
#                     st.markdown(f"- **Similarity Score:** `{src['score']:.4f}`")
#                     st.markdown(f"- **Index in FAISS:** `{src['index']}`")

#                 # Citation export
#                 citation_texts = []
#                 for src in sources:
#                     title = src.get("title", "Untitled")
#                     authors_val = src.get("authors", [])
#                     authors = (
#                         ", ".join(authors_val)
#                         if isinstance(authors_val, list)
#                         else str(authors_val)
#                     )
#                     citation = f"{authors} (arXiv). {title}."
#                     citation_texts.append(citation)
#                 full_citation_block = "\n".join(citation_texts)
#                 st.text_area(
#                     "📋 Exportable citations", value=full_citation_block, height=120
#                 )
#                 st.download_button(
#                     label="⬇️ Download citations",
#                     data=full_citation_block,
#                     file_name=f"citations_q{i}.txt",
#                     mime="text/plain",
#                     key=f"download_q{i}",
#                 )

#         # ===== Visual Analytics: Score Distribution =====
#         scores = [s["score"] for s in sources]
#         titles = [
#             s["title"][:40] + "..." if len(s["title"]) > 40 else s["title"]
#             for s in sources
#         ]

#         if scores and titles:
#             fig, ax = plt.subplots(figsize=(8, max(1, len(titles)) * 0.45))
#             ax.barh(titles, scores, color="skyblue")
#             ax.set_xlabel("Relevance Score")
#             ax.set_title("Score Distribution of Retrieved Papers")
#             ax.tick_params(axis="y", labelsize=9)
#             st.pyplot(fig)

#         if show_debug and sources:
#             st.markdown(f"**🧾 Retrieved Context for Q{i}**")
#             try:
#                 with open(
#                     "embeddings/paper_embeddings.json", "r", encoding="utf-8"
#                 ) as f:
#                     papers = json.load(f)
#                 context_blocks = []
#                 for k, src in enumerate(sources, start=1):
#                     idx = src["index"]
#                     if 0 <= idx < len(papers):
#                         paper = papers[idx]
#                         title = paper.get("title", "No Title")
#                         authors = paper.get("authors", "")
#                         content = (
#                             paper.get("chunk_text")
#                             or paper.get("text")
#                             or paper.get("abstract")
#                             or ""
#                         )
#                         block = (
#                             f"[{k}] Title: {title}\nAuthors: {authors}\nContent: {content}\n"
#                         )
#                         context_blocks.append(block)
#                 if context_blocks:
#                     st.text("\n\n".join(context_blocks[:3]))
#                 else:
#                     st.info("No context blocks available for these sources.")
#             except Exception as e:
#                 st.error(f"Could not load context: {e}")
# else:
#     st.info(
#         "Enter a question and click **Run RAG Query** to begin. "
#         "Your conversation will appear here as you ask questions."
#     )

# # =======================
# # Summarization UI
# # =======================
# st.markdown("### 📄 Paper Summarization")

# summarize_toggle = st.checkbox("Summarize a specific paper")

# if summarize_toggle:
#     try:
#         with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
#             papers = json.load(f)
#         titles = [p.get("title", "No Title") for p in papers[:50]]
#         selected_title = st.selectbox("Select a paper to summarize:", titles)

#         if st.button("Summarize Paper"):
#             with st.spinner("✍️ Generating summary..."):
#                 summary = summarize_paper_by_title(selected_title)
#             st.markdown("#### Summary")
#             st.markdown(summary)
#     except Exception as e:
#         st.error(f"Could not load papers for summarization: {e}")





# import matplotlib.pyplot as plt
# import streamlit as st
# import json
# import requests  # to call FastAPI backend
# from rag_query import search_and_answer  # still imported but no longer used for RAG calls


# # =======================
# # Shared Dial (AzureOpenAI) client
# # =======================
# def get_dial_client():
#     """Create and return a Dial / AzureOpenAI client."""
#     from openai import AzureOpenAI

#     # ⚠️ For safety, consider moving the API key to an environment variable.
#     client = AzureOpenAI(
#         api_key="dial-8cgs24mz11f17skiwogufit8zum",
#         api_version="2024-02-01",
#         azure_endpoint="https://ai-proxy.lab.epam.com",
#     )
#     return client


# def summarize_paper_by_title(title):
#     """Find chunks matching the selected title and summarize them using Dial API."""
#     try:
#         with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
#             papers = json.load(f)
#     except Exception as e:
#         return f"❌ Failed to load embeddings: {e}"

#     matching_chunks = [
#         p.get("chunk_text") or p.get("text") or p.get("abstract") or p.get("title")
#         for p in papers
#         if p.get("title", "").strip() == title.strip()
#     ]
#     if not matching_chunks:
#         return "❌ No chunks found for the selected paper."

#     context = "\n\n".join(matching_chunks)
#     context = context[:3500]

#     client = get_dial_client()

#     messages = [
#         {
#             "role": "system",
#             "content": "You are a research assistant. Summarize the following paper content clearly and concisely.",
#         },
#         {
#             "role": "user",
#             "content": f"CONTENT:\n{context}\n\nPlease summarize this paper.",
#         },
#     ]

#     try:
#         resp = client.chat.completions.create(
#             model="gpt-4o-mini-2024-07-18",
#             messages=messages,
#             temperature=0.3,
#             max_tokens=600,
#         )
#         return resp.choices[0].message.content.strip()
#     except Exception as e:
#         return f"❌ Error during summarization: {e}"


# # =======================
# # Fallback answer when RAG finds no useful papers
# # =======================
# def answer_with_dial_fallback(query, chat_history=None):
#     """
#     Use Dial API to answer the user's question directly (no RAG),
#     e.g. when no relevant papers were found.
#     """
#     client = get_dial_client()

#     messages = [
#         {
#             "role": "system",
#             "content": (
#                 "You are a helpful research assistant. "
#                 "The retrieval system could not find relevant indexed papers for the user's question. "
#                 "Based on your general knowledge, give a clear, accurate explanation of the topic anyway. "
#                 "If appropriate, mention that the answer is based on general knowledge rather than specific retrieved papers."
#             ),
#         }
#     ]

#     # Optional: include previous conversation as context
#     if chat_history:
#         for turn in chat_history:
#             messages.append({"role": turn["role"], "content": turn["content"]})

#     try:
#         resp = client.chat.completions.create(
#             model="gpt-4o-mini-2024-07-18",
#             messages=messages,
#             temperature=0.4,
#             max_tokens=700,
#         )
#         return resp.choices[0].message.content.strip()
#     except Exception as e:
#         return f"❌ Error during fallback answering: {e}"


# # =======================
# # Streamlit UI Setup
# # =======================
# st.set_page_config(
#     page_title="RESEARCH-AI",
#     layout="wide",
#     initial_sidebar_state="expanded",
# )

# # =======================
# # Session state
# # =======================
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []
# if "last_sources" not in st.session_state:
#     st.session_state.last_sources = []
# if "messages" not in st.session_state:
#     st.session_state.messages = []


# # =======================
# # Global styling
# # =======================
# st.markdown(
#     """
#     <style>
#     :root {
#         --primary: #0052cc;
#         --primary-soft: #e6f0ff;
#         --accent: #ff7a59;
#         --bg-main: #edf3ff;
#     }

#     html, body {
#         font-family: "Segoe UI", system-ui, -apple-system, BlinkMacSystemFont, sans-serif;
#         background-color: var(--bg-main);
#     }

#     .block-container {
#         padding-top: 3.5rem;      /* enough room so hero is not cut */
#         padding-bottom: 3rem;
#         max-width: 1200px;
#     }

#     /* Hero header card */
#     .hero-card {
#         background: linear-gradient(120deg, #0052cc, #2d8cff);
#         border-radius: 18px;
#         padding: 22px 26px 18px 26px;
#         margin-top: 10px;
#         margin-bottom: 22px;
#         color: white;
#         box-shadow: 0 14px 35px rgba(0, 0, 0, 0.18);
#     }
#     .hero-title {
#         font-size: 34px;
#         font-weight: 800;
#         letter-spacing: 0.03em;
#         margin-bottom: 0px;
#     }
#     .hero-subtitle {
#         margin-top: 4px;
#         opacity: 0.9;
#         font-size: 16px;
#     }

#     /* Input panel */
#     .panel {
#         background: white;
#         border-radius: 16px;
#         padding: 18px 20px 16px 20px;
#         box-shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
#         margin-bottom: 16px;
#         border: 1px solid rgba(148, 163, 184, 0.18);
#     }

#     .stTextInput > div > input {
#         font-size: 15px;
#         padding: 0.6rem 0.75rem;
#         border-radius: 10px;
#         border: 1px solid #cbd5e1;
#         background-color: #f8fafc;
#     }

#     .stButton > button {
#         background: linear-gradient(120deg, #0052cc, #2d8cff);
#         color: white;
#         font-weight: 600;
#         border-radius: 999px;
#         padding: 0.55rem 1.65rem;
#         border: none;
#         box-shadow: 0 6px 12px rgba(37, 99, 235, 0.35);
#     }
#     .stButton > button:hover {
#         filter: brightness(1.03);
#         transform: translateY(-1px);
#         box-shadow: 0 10px 24px rgba(37, 99, 235, 0.35);
#     }

#     .stCheckbox > label {
#         font-size: 14px;
#     }

#     .stExpander > div > div {
#         background-color: #f8fafc;
#         border-radius: 10px;
#         border: 1px solid #e2e8f0;
#     }

#     /* Conversation header */
#     .conversation-title {
#         font-size: 24px;
#         font-weight: 800;
#         margin-top: 12px;
#         margin-bottom: 6px;
#         display: flex;
#         align-items: center;
#         gap: 8px;
#     }
#     .conversation-title span.icon {
#         font-size: 22px;
#     }

#     /* Chat bubbles */
#     .q-bubble {
#         background: white;
#         border-radius: 14px;
#         padding: 10px 14px;
#         border: 1px solid #cbd5e1;
#         margin-bottom: 4px;
#         font-weight: 600;
#     }
#     .a-bubble {
#         background: #f9fafb;
#         border-radius: 14px;
#         padding: 12px 14px;
#         border: 1px solid #e2e8f0;
#         margin-bottom: 10px;
#     }

#     /* Sidebar styling */
#     section[data-testid="stSidebar"] {
#         background: linear-gradient(180deg, #f4f7ff, #e4ecff);
#         border-right: 1px solid #c7d2fe;
#     }
#     section[data-testid="stSidebar"] .sidebar-inner {
#         padding-top: 8px;
#     }
#     .sidebar-title {
#         font-size: 22px;
#         font-weight: 800;
#         color: #0052cc;
#         margin-bottom: 12px;
#         display: flex;
#         align-items: center;
#         gap: 8px;
#     }
#     .sidebar-title span.icon {
#         font-size: 22px;
#     }

#     .sidebar-clear {
#         width: 100%;
#         border-radius: 999px !important;
#         font-weight: 600 !important;
#     }

#     .sidebar-expander > div {
#         border-radius: 12px !important;
#         border: 1px solid #cbd5e1 !important;
#         background: #f8fafc !important;
#     }
#     </style>
#     """,
#     unsafe_allow_html=True,
# )

# # =======================
# # Sidebar: Chat History + Clear Button
# # =======================
# with st.sidebar:
#     st.markdown("<div class='sidebar-inner'>", unsafe_allow_html=True)

#     st.markdown(
#         "<div class='sidebar-title'><span class='icon'>💬</span>"
#         "<span>Chat History</span></div>",
#         unsafe_allow_html=True,
#     )

#     clear_btn = st.button("🗑️ Clear Chat", use_container_width=True)
#     if clear_btn:
#         st.session_state.chat_history = []
#         st.session_state.messages = []
#         st.session_state.last_sources = []
#         st.success("Chat cleared.")

#     if st.session_state.messages:
#         for i, msg in enumerate(st.session_state.messages, start=1):
#             query_preview = (
#                 msg["query"][:42] + "..." if len(msg["query"]) > 42 else msg["query"]
#             )
#             with st.expander(f"Q{i}: {query_preview}", icon="💡"):
#                 st.markdown(msg["answer"])
#     else:
#         st.info("No chat yet. Ask your first question!")

#     st.markdown("</div>", unsafe_allow_html=True)

# # =======================
# # Hero header
# # =======================
# st.markdown(
#     """
#     <div class="hero-card">
#         <div class="hero-title">RESEARCH-AI</div>
#         <div class="hero-subtitle">
#             Your AI-powered companion for exploring research papers, querying embeddings, and generating summaries.
#         </div>
#     </div>
#     """,
#     unsafe_allow_html=True,
# )

# # =======================
# # Query panel
# # =======================
# st.markdown('<div class="panel">', unsafe_allow_html=True)

# col1, col2 = st.columns([3.5, 1])
# with col1:
#     query = st.text_input(
#         "🔍 Enter your research question:",
#         placeholder="e.g. How can holonomic quantum gates be improved under environmental noise?",
#     )
# with col2:
#     show_debug = st.checkbox("Show retrieved context", value=False)

# with st.expander("🔎 Filters (optional)"):
#     author_filter = st.text_input("Filter by author", placeholder="e.g. Koichi Fujii")
#     category_filter = st.text_input(
#         "Filter by category", placeholder="e.g. Quantum Physics"
#     )
#     year_filter = st.text_input("Filter by year", placeholder="e.g. 2021")

# run_col, _ = st.columns([1, 3])
# with run_col:
#     run_query = st.button("Run RAG Query")

# st.markdown("</div>", unsafe_allow_html=True)

# # =======================
# # Submit Button logic (calls FastAPI)
# # =======================
# BACKEND_URL = "http://127.0.0.1:8000"  # local FastAPI


# if run_query and query.strip():
#     # Add the raw user turn to chat history (for display + Dial fallback)
#     st.session_state.chat_history.append({"role": "user", "content": query})

#     # Build an "effective" query that includes previous context
#     # This helps RAG understand follow-ups like "explain more" or "go deeper".
#     effective_query = query
#     if st.session_state.messages:
#         # Take the last assistant answer as context
#         last_answer = st.session_state.messages[-1]["answer"]
#         effective_query = (
#             "Previous assistant answer:\n"
#             + last_answer
#             + "\n\nUser follow-up question:\n"
#             + query
#         )

#     with st.spinner(
#         "🔎 Retrieving context and generating answer (via FastAPI backend)..."
#     ):
#         try:
#             payload = {
#                 "query": effective_query,
#                 "chat_history": st.session_state.chat_history,
#                 "author": author_filter or None,
#                 "category": category_filter or None,
#                 "year": year_filter or None,
#             }

#             response = requests.post(
#                 f"{BACKEND_URL}/rag_query", json=payload, timeout=60
#             )

#             if response.status_code != 200:
#                 answer = f"❌ Backend error {response.status_code}: {response.text}"
#                 sources = []
#             else:
#                 data = response.json()
#                 answer = data.get("answer", "No answer returned from backend.")
#                 sources = data.get("sources", [])
#         except Exception as e:
#             answer = f"❌ Error calling FastAPI backend: {e}"
#             sources = []

#     # ----- Fallback: if RAG found nothing useful, call Dial directly -----
#     if (
#         not sources
#         or ("No relevant documents" in answer)
#         or ("No relevant papers" in answer)
#         or ("I cannot find" in answer)
#     ):
#         fallback_answer = answer_with_dial_fallback(
#             query, st.session_state.chat_history
#         )
#         answer = (
#             fallback_answer
#             + "\n\n_(Note: I couldn't find a strong, direct answer in the indexed papers "
#             "for this question, so the explanation is partly based on general knowledge. "
#             "The papers listed below are simply the closest matches from the index.)_"
#         )
#         # IMPORTANT: we do NOT clear `sources` here anymore.
#         # We keep whatever RAG retrieved so the UI can still show related papers.

#     # Save assistant turn
#     st.session_state.chat_history.append({"role": "assistant", "content": answer})
#     st.session_state.last_sources = sources
#     st.session_state.messages.append(
#         {
#             "query": query,
#             "answer": answer,
#             "sources": sources,
#         }
#     )

# # =======================
# # Display conversation
# # =======================
# st.markdown(
#     "<div class='conversation-title'><span class='icon'>🧠</span>"
#     "<span>Conversation</span></div>",
#     unsafe_allow_html=True,
# )

# if st.session_state.messages:
#     for i, msg in enumerate(st.session_state.messages, start=1):
#         st.markdown(
#             f"<div class='q-bubble'>Q{i}: {msg['query']}</div>",
#             unsafe_allow_html=True,
#         )

#         st.markdown(
#             f"<div class='a-bubble'>{msg['answer']}</div>",
#             unsafe_allow_html=True,
#         )

#         sources = msg.get("sources", [])
#         if sources:
#             with st.expander(f"📚 Sources for Q{i}"):
#                 for j, src in enumerate(sources, start=1):
#                     st.markdown(f"**[{j}] {src['title']}**")
#                     st.markdown(f"- **Authors:** {src['authors']}")
#                     st.markdown(f"- **Similarity Score:** `{src['score']:.4f}`")
#                     st.markdown(f"- **Index in FAISS:** `{src['index']}`")

#                 # Citation export
#                 citation_texts = []
#                 for src in sources:
#                     title = src.get("title", "Untitled")
#                     authors_val = src.get("authors", [])
#                     authors = (
#                         ", ".join(authors_val)
#                         if isinstance(authors_val, list)
#                         else str(authors_val)
#                     )
#                     citation = f"{authors} (arXiv). {title}."
#                     citation_texts.append(citation)
#                 full_citation_block = "\n".join(citation_texts)
#                 st.text_area(
#                     "📋 Exportable citations", value=full_citation_block, height=120
#                 )
#                 st.download_button(
#                     label="⬇️ Download citations",
#                     data=full_citation_block,
#                     file_name=f"citations_q{i}.txt",
#                     mime="text/plain",
#                     key=f"download_q{i}",
#                 )

#         # ===== Visual Analytics: Score Distribution =====
#         scores = [s["score"] for s in sources]
#         titles = [
#             s["title"][:40] + "..." if len(s["title"]) > 40 else s["title"]
#             for s in sources
#         ]

#         if scores and titles:
#             fig, ax = plt.subplots(figsize=(8, max(1, len(titles)) * 0.45))
#             ax.barh(titles, scores, color="skyblue")
#             ax.set_xlabel("Relevance Score")
#             ax.set_title("Score Distribution of Retrieved Papers")
#             ax.tick_params(axis="y", labelsize=9)
#             st.pyplot(fig)

#         if show_debug and sources:
#             st.markdown(f"**🧾 Retrieved Context for Q{i}**")
#             try:
#                 with open(
#                     "embeddings/paper_embeddings.json", "r", encoding="utf-8"
#                 ) as f:
#                     papers = json.load(f)
#                 context_blocks = []
#                 for k, src in enumerate(sources, start=1):
#                     idx = src["index"]
#                     if 0 <= idx < len(papers):
#                         paper = papers[idx]
#                         title = paper.get("title", "No Title")
#                         authors = paper.get("authors", "")
#                         content = (
#                             paper.get("chunk_text")
#                             or paper.get("text")
#                             or paper.get("abstract")
#                             or ""
#                         )
#                         block = (
#                             f"[{k}] Title: {title}\nAuthors: {authors}\nContent: {content}\n"
#                         )
#                         context_blocks.append(block)
#                 if context_blocks:
#                     st.text("\n\n".join(context_blocks[:3]))
#                 else:
#                     st.info("No context blocks available for these sources.")
#             except Exception as e:
#                 st.error(f"Could not load context: {e}")
# else:
#     st.info(
#         "Enter a question and click **Run RAG Query** to begin. "
#         "Your conversation will appear here as you ask questions."
#     )

# # =======================
# # Summarization UI
# # =======================
# st.markdown("### 📄 Paper Summarization")

# summarize_toggle = st.checkbox("Summarize a specific paper")

# if summarize_toggle:
#     try:
#         with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
#             papers = json.load(f)
#         titles = [p.get("title", "No Title") for p in papers[:50]]
#         selected_title = st.selectbox("Select a paper to summarize:", titles)

#         if st.button("Summarize Paper"):
#             with st.spinner("✍️ Generating summary..."):
#                 summary = summarize_paper_by_title(selected_title)
#             st.markdown("#### Summary")
#             st.markdown(summary)
#     except Exception as e:
#         st.error(f"Could not load papers for summarization: {e}")





import os
import matplotlib.pyplot as plt
import streamlit as st
import json
import requests  # to call FastAPI backend
from dotenv import load_dotenv

load_dotenv()


# =======================
# Shared Dial (AzureOpenAI) client
# =======================
def get_dial_client():
    """Create and return a Dial / AzureOpenAI client using env vars."""
    from openai import AzureOpenAI

    api_key = os.getenv("DIAL_API_KEY")
    endpoint = os.getenv("AZURE_ENDPOINT")
    api_version = os.getenv("DIAL_API_VERSION", "2024-02-01")

    if not api_key or not endpoint:
        raise RuntimeError(
            "DIAL_API_KEY or AZURE_ENDPOINT not set. "
            "Check your .env file or environment variables."
        )

    client = AzureOpenAI(
        api_key=api_key,
        api_version=api_version,
        azure_endpoint=endpoint,
    )
    return client


def summarize_paper_by_title(title):
    """Find chunks matching the selected title and summarize them using Dial API."""
    try:
        with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
            papers = json.load(f)
    except Exception as e:
        return f"❌ Failed to load embeddings: {e}"

    matching_chunks = [
        p.get("chunk_text") or p.get("text") or p.get("abstract") or p.get("title")
        for p in papers
        if p.get("title", "").strip() == title.strip()
    ]
    if not matching_chunks:
        return "❌ No chunks found for the selected paper."

    context = "\n\n".join(matching_chunks)
    context = context[:3500]

    client = get_dial_client()

    messages = [
        {
            "role": "system",
            "content": "You are a research assistant. Summarize the following paper content clearly and concisely.",
        },
        {
            "role": "user",
            "content": f"CONTENT:\n{context}\n\nPlease summarize this paper.",
        },
    ]

    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini-2024-07-18",
            messages=messages,
            temperature=0.3,
            max_tokens=600,
        )
        return resp.choices[0].message.content.strip()
    except Exception as e:
        return f"❌ Error during summarization: {e}"


# =======================
# Fallback answer when RAG finds no useful papers
# =======================
def answer_with_dial_fallback(query, chat_history=None):
    """
    Use Dial API to answer the user's question directly (no RAG),
    e.g. when no relevant papers were found.
    """
    client = get_dial_client()

    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful research assistant. "
                "The retrieval system could not find relevant indexed papers for the user's question. "
                "Based on your general knowledge, give a clear, accurate explanation of the topic anyway. "
                "If appropriate, mention that the answer is based on general knowledge rather than specific retrieved papers."
            ),
        }
    ]

    # Optional: include previous conversation as context
    if chat_history:
        for turn in chat_history:
            messages.append({"role": turn["role"], "content": turn["content"]})

    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini-2024-07-18",
            messages=messages,
            temperature=0.4,
            max_tokens=700,
        )
        return resp.choices[0].message.content.strip()
    except Exception as e:
        return f"❌ Error during fallback answering: {e}"


# =======================
# Streamlit UI Setup
# =======================
st.set_page_config(
    page_title="RESEARCH-AI",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =======================
# Session state
# =======================
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "last_sources" not in st.session_state:
    st.session_state.last_sources = []
if "messages" not in st.session_state:
    st.session_state.messages = []


# =======================
# Global styling
# =======================
st.markdown(
    """
    <style>
    :root {
        --primary: #0052cc;
        --primary-soft: #e6f0ff;
        --accent: #ff7a59;
        --bg-main: #edf3ff;
    }

    html, body {
        font-family: "Segoe UI", system-ui, -apple-system, BlinkMacSystemFont, sans-serif;
        background-color: var(--bg-main);
    }

    .block-container {
        padding-top: 3.5rem;      /* enough room so hero is not cut */
        padding-bottom: 3rem;
        max-width: 1200px;
    }

    /* Hero header card */
    .hero-card {
        background: linear-gradient(120deg, #0052cc, #2d8cff);
        border-radius: 18px;
        padding: 22px 26px 18px 26px;
        margin-top: 10px;
        margin-bottom: 22px;
        color: white;
        box-shadow: 0 14px 35px rgba(0, 0, 0, 0.18);
    }
    .hero-title {
        font-size: 34px;
        font-weight: 800;
        letter-spacing: 0.03em;
        margin-bottom: 0px;
    }
    .hero-subtitle {
        margin-top: 4px;
        opacity: 0.9;
        font-size: 16px;
    }

    /* Input panel */
    .panel {
        background: white;
        border-radius: 16px;
        padding: 18px 20px 16px 20px;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
        margin-bottom: 16px;
        border: 1px solid rgba(148, 163, 184, 0.18);
    }

    .stTextInput > div > input {
        font-size: 15px;
        padding: 0.6rem 0.75rem;
        border-radius: 10px;
        border: 1px solid #cbd5e1;
        background-color: #f8fafc;
    }

    .stButton > button {
        background: linear-gradient(120deg, #0052cc, #2d8cff);
        color: white;
        font-weight: 600;
        border-radius: 999px;
        padding: 0.55rem 1.65rem;
        border: none;
        box-shadow: 0 6px 12px rgba(37, 99, 235, 0.35);
    }
    .stButton > button:hover {
        filter: brightness(1.03);
        transform: translateY(-1px);
        box-shadow: 0 10px 24px rgba(37, 99, 235, 0.35);
    }

    .stCheckbox > label {
        font-size: 14px;
    }

    .stExpander > div > div {
        background-color: #f8fafc;
        border-radius: 10px;
        border: 1px solid #e2e8f0;
    }

    /* Conversation header */
    .conversation-title {
        font-size: 24px;
        font-weight: 800;
        margin-top: 12px;
        margin-bottom: 6px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .conversation-title span.icon {
        font-size: 22px;
    }

    /* Chat bubbles */
    .q-bubble {
        background: white;
        border-radius: 14px;
        padding: 10px 14px;
        border: 1px solid #cbd5e1;
        margin-bottom: 4px;
        font-weight: 600;
    }
    .a-bubble {
        background: #f9fafb;
        border-radius: 14px;
        padding: 12px 14px;
        border: 1px solid #e2e8f0;
        margin-bottom: 10px;
    }

    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #f4f7ff, #e4ecff);
        border-right: 1px solid #c7d2fe;
    }
    section[data-testid="stSidebar"] .sidebar-inner {
        padding-top: 8px;
    }
    .sidebar-title {
        font-size: 22px;
        font-weight: 800;
        color: #0052cc;
        margin-bottom: 12px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .sidebar-title span.icon {
        font-size: 22px;
    }

    .sidebar-clear {
        width: 100%;
        border-radius: 999px !important;
        font-weight: 600 !important;
    }

    .sidebar-expander > div {
        border-radius: 12px !important;
        border: 1px solid #cbd5e1 !important;
        background: #f8fafc !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# =======================
# Sidebar: Chat History + Clear Button
# =======================
with st.sidebar:
    st.markdown("<div class='sidebar-inner'>", unsafe_allow_html=True)

    st.markdown(
        "<div class='sidebar-title'><span class='icon'>💬</span>"
        "<span>Chat History</span></div>",
        unsafe_allow_html=True,
    )

    clear_btn = st.button("🗑️ Clear Chat", use_container_width=True)
    if clear_btn:
        st.session_state.chat_history = []
        st.session_state.messages = []
        st.session_state.last_sources = []
        st.success("Chat cleared.")

    if st.session_state.messages:
        for i, msg in enumerate(st.session_state.messages, start=1):
            query_preview = (
                msg["query"][:42] + "..." if len(msg["query"]) > 42 else msg["query"]
            )
            with st.expander(f"Q{i}: {query_preview}", icon="💡"):
                st.markdown(msg["answer"])
    else:
        st.info("No chat yet. Ask your first question!")

    st.markdown("</div>", unsafe_allow_html=True)

# =======================
# Hero header
# =======================
st.markdown(
    """
    <div class="hero-card">
        <div class="hero-title">RESEARCH-AI</div>
        <div class="hero-subtitle">
            Your AI-powered companion for exploring research papers, querying embeddings, and generating summaries.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# =======================
# Query panel
# =======================
st.markdown('<div class="panel">', unsafe_allow_html=True)

col1, col2 = st.columns([3.5, 1])
with col1:
    query = st.text_input(
        "🔍 Enter your research question:",
        placeholder="e.g. How can holonomic quantum gates be improved under environmental noise?",
    )
with col2:
    show_debug = st.checkbox("Show retrieved context", value=False)

with st.expander("🔎 Filters (optional)"):
    author_filter = st.text_input("Filter by author", placeholder="e.g. Koichi Fujii")
    category_filter = st.text_input(
        "Filter by category", placeholder="e.g. Quantum Physics"
    )
    year_filter = st.text_input("Filter by year", placeholder="e.g. 2021")

run_col, _ = st.columns([1, 3])
with run_col:
    run_query = st.button("Run RAG Query")

st.markdown("</div>", unsafe_allow_html=True)

# =======================
# Submit Button logic (calls FastAPI)
# =======================
BACKEND_URL = "http://127.0.0.1:8000"  # local FastAPI


if run_query and query.strip():
    # Add the raw user turn to chat history (for display + Dial fallback)
    st.session_state.chat_history.append({"role": "user", "content": query})

    # Build an "effective" query that includes previous context
    # This helps RAG understand follow-ups like "explain more" or "go deeper".
    effective_query = query
    if st.session_state.messages:
        # Take the last assistant answer as context
        last_answer = st.session_state.messages[-1]["answer"]
        effective_query = (
            "Previous assistant answer:\n"
            + last_answer
            + "\n\nUser follow-up question:\n"
            + query
        )

    with st.spinner(
        "🔎 Retrieving context and generating answer (via FastAPI backend)..."
    ):
        try:
            payload = {
                "query": effective_query,
                "chat_history": st.session_state.chat_history,
                "author": author_filter or None,
                "category": category_filter or None,
                "year": year_filter or None,
            }

            response = requests.post(
                f"{BACKEND_URL}/rag_query", json=payload, timeout=60
            )

            if response.status_code != 200:
                answer = f"❌ Backend error {response.status_code}: {response.text}"
                sources = []
            else:
                data = response.json()
                answer = data.get("answer", "No answer returned from backend.")
                sources = data.get("sources", [])
        except Exception as e:
            answer = f"❌ Error calling FastAPI backend: {e}"
            sources = []

    # ----- Fallback: if RAG found nothing useful, call Dial directly -----
    if (
        not sources
        or ("No relevant documents" in answer)
        or ("No relevant papers" in answer)
        or ("I cannot find" in answer)
    ):
        fallback_answer = answer_with_dial_fallback(
            query, st.session_state.chat_history
        )
        answer = (
            fallback_answer
            + "\n\n_(Note: I couldn't find a strong, direct answer in the indexed papers "
            "for this question, so the explanation is partly based on general knowledge. "
            "The papers listed below are simply the closest matches from the index.)_"
        )
        # IMPORTANT: we do NOT clear `sources` here anymore.
        # We keep whatever RAG retrieved so the UI can still show related papers.

    # Save assistant turn
    st.session_state.chat_history.append({"role": "assistant", "content": answer})
    st.session_state.last_sources = sources
    st.session_state.messages.append(
        {
            "query": query,
            "answer": answer,
            "sources": sources,
        }
    )

# =======================
# Display conversation
# =======================
st.markdown(
    "<div class='conversation-title'><span class='icon'>🧠</span>"
    "<span>Conversation</span></div>",
    unsafe_allow_html=True,
)

if st.session_state.messages:
    for i, msg in enumerate(st.session_state.messages, start=1):
        st.markdown(
            f"<div class='q-bubble'>Q{i}: {msg['query']}</div>",
            unsafe_allow_html=True,
        )

        st.markdown(
            f"<div class='a-bubble'>{msg['answer']}</div>",
            unsafe_allow_html=True,
        )

        sources = msg.get("sources", [])
        if sources:
            with st.expander(f"📚 Sources for Q{i}"):
                for j, src in enumerate(sources, start=1):
                    st.markdown(f"**[{j}] {src['title']}**")
                    st.markdown(f"- **Authors:** {src['authors']}")
                    st.markdown(f"- **Similarity Score:** `{src['score']:.4f}`")
                    st.markdown(f"- **Index in FAISS:** `{src['index']}`")

                # Citation export
                citation_texts = []
                for src in sources:
                    title = src.get("title", "Untitled")
                    authors_val = src.get("authors", [])
                    authors = (
                        ", ".join(authors_val)
                        if isinstance(authors_val, list)
                        else str(authors_val)
                    )
                    citation = f"{authors} (arXiv). {title}."
                    citation_texts.append(citation)
                full_citation_block = "\n".join(citation_texts)
                st.text_area(
                    "📋 Exportable citations", value=full_citation_block, height=120
                )
                st.download_button(
                    label="⬇️ Download citations",
                    data=full_citation_block,
                    file_name=f"citations_q{i}.txt",
                    mime="text/plain",
                    key=f"download_q{i}",
                )

        # ===== Visual Analytics: Score Distribution =====
        scores = [s["score"] for s in sources]
        titles = [
            s["title"][:40] + "..." if len(s["title"]) > 40 else s["title"]
            for s in sources
        ]

        if scores and titles:
            fig, ax = plt.subplots(figsize=(8, max(1, len(titles)) * 0.45))
            ax.barh(titles, scores, color="skyblue")
            ax.set_xlabel("Relevance Score")
            ax.set_title("Score Distribution of Retrieved Papers")
            ax.tick_params(axis="y", labelsize=9)
            st.pyplot(fig)

        if show_debug and sources:
            st.markdown(f"**🧾 Retrieved Context for Q{i}**")
            try:
                with open(
                    "embeddings/paper_embeddings.json", "r", encoding="utf-8"
                ) as f:
                    papers = json.load(f)
                context_blocks = []
                for k, src in enumerate(sources, start=1):
                    idx = src["index"]
                    if 0 <= idx < len(papers):
                        paper = papers[idx]
                        title = paper.get("title", "No Title")
                        authors = paper.get("authors", "")
                        content = (
                            paper.get("chunk_text")
                            or paper.get("text")
                            or paper.get("abstract")
                            or ""
                        )
                        block = (
                            f"[{k}] Title: {title}\nAuthors: {authors}\nContent: {content}\n"
                        )
                        context_blocks.append(block)
                if context_blocks:
                    st.text("\n\n".join(context_blocks[:3]))
                else:
                    st.info("No context blocks available for these sources.")
            except Exception as e:
                st.error(f"Could not load context: {e}")
else:
    st.info(
        "Enter a question and click **Run RAG Query** to begin. "
        "Your conversation will appear here as you ask questions."
    )

# =======================
# Summarization UI
# =======================
st.markdown("### 📄 Paper Summarization")

summarize_toggle = st.checkbox("Summarize a specific paper")

if summarize_toggle:
    try:
        with open("embeddings/paper_embeddings.json", "r", encoding="utf-8") as f:
            papers = json.load(f)
        titles = [p.get("title", "No Title") for p in papers[:50]]
        selected_title = st.selectbox("Select a paper to summarize:", titles)

        if st.button("Summarize Paper"):
            with st.spinner("✍️ Generating summary..."):
                summary = summarize_paper_by_title(selected_title)
            st.markdown("#### Summary")
            st.markdown(summary)
    except Exception as e:
        st.error(f"Could not load papers for summarization: {e}")



























