# 🤖 AI Research Agent with Semantic Memory

> An Agentic AI application that combines **Google Gemini 2.5 Flash**, **SERPER API**, **FAISS**, and **Sentence Transformers** to deliver grounded, context-aware answers with persistent semantic memory.

---

## ✨ Features

- 🌐 Real-time web search using SERPER API
- 🤖 Powered by Google Gemini 2.5 Flash
- 🧠 Semantic memory using Sentence Transformers
- ⚡ FAISS vector similarity search
- 📚 Retrieval-Augmented Generation (RAG)
- 💾 Persistent local memory
- 🔐 Secure API management using `.env`
- 🧩 Modular and extensible architecture

---

## 🏗️ Architecture

```text
                    User Question
                          │
                          ▼
                 Semantic Memory (FAISS)
                          │
            ┌─────────────┴─────────────┐
            │                           │
       Cache Hit                  Cache Miss
            │                           │
            ▼                           ▼
   Return Cached Answer         SERPER API Search
                                        │
                                        ▼
                              Search Result Context
                                        │
                                        ▼
                              Gemini 2.5 Flash
                                        │
                                        ▼
                          Store in Semantic Memory
                                        │
                                        ▼
                                 Final Response
```

---

## 🚀 Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Application Development |
| Google Gemini 2.5 Flash | LLM |
| SERPER API | Web Search |
| Sentence Transformers | Embeddings |
| FAISS | Vector Similarity Search |
| NumPy | Numerical Computing |
| python-dotenv | Environment Variables |
| requests | REST API Calls |

---

## 📂 Project Structure

```text
research_agent_gemini/
│
├── agent.py
├── prompts.py
├── requirements.txt
├── .env
├── .gitignore
│
├── tools/
│   ├── search.py
│   └── memory.py
│
└── memory.pkl
```

---

## ⚙️ Installation

```bash
git clone https://github.com/yourusername/research_agent_gemini.git

cd research_agent_gemini

pip install -r requirements.txt
```

Create a `.env` file:

```text
GEMINI_API_KEY=your_gemini_api_key
SERPER_API_KEY=your_serper_api_key
```

---

## ▶️ Usage

```bash
python agent.py "Explain the use of LangGraph"
```

---

## 🧠 Workflow

1. User asks a question.
2. Generate an embedding using Sentence Transformers.
3. Search FAISS for similar questions.
4. If a match exists, return the cached answer.
5. Otherwise, query SERPER API.
6. Build context from search results.
7. Generate a grounded response using Gemini.
8. Store the new question and answer in semantic memory.

---

## Sample Outputs

SERPER search:
<img width="1254" height="924" alt="image" src="https://github.com/user-attachments/assets/5e304268-5cfc-41e9-9e1a-cf8ac78680bd" />
<img width="1232" height="497" alt="image" src="https://github.com/user-attachments/assets/72e2d83d-f92e-4d90-a6cd-985c215f8366" />

Similarity search and retrieval:
<img width="1237" height="392" alt="image" src="https://github.com/user-attachments/assets/a676a2b0-6640-4672-920b-302630ee6a94" />

## 🎯 AI Concepts Demonstrated

- Agentic AI
- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Vector Embeddings
- FAISS
- Tool Calling
- Prompt Engineering
- Persistent Memory
- LLM Orchestration
- External Knowledge Retrieval

---

## 🚀 Future Improvements

- LangGraph workflow orchestration
- Multi-agent collaboration
- Streamlit UI
- Docker deployment
- CI/CD
- Hybrid search
- Logging & monitoring
- Async execution
- Conversation memory

---

## 👨‍💻 Author

Built as a hands-on project to explore modern **Agentic AI**, **Retrieval-Augmented Generation (RAG)**, **semantic search**, and **LLM application development** using Google Gemini and SERPER API.
