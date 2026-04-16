# 🤖 Chatbot (RAG + FastAPI)

A production-ready AI chatbot built using **Retrieval-Augmented Generation (RAG)**, powered by **FastAPI**, **Groq (LLaMA 3)**, and **ChromaDB**.

This chatbot can answer questions based on custom documents (like AttendMate data) and is integrated into a **floating UI chatbot widget** for real-world web apps.

---

## 🚀 Features

* 💬 Floating chatbot UI (draggable + animated)
* ⚡ FastAPI backend for high performance
* 🧠 RAG pipeline (context-aware answers)
* 🔍 Semantic search using embeddings
* 🤖 LLM support via Groq (LLaMA 3)
* 📄 Document-based Q&A (custom knowledge)
* 🔁 Session-based memory handling
* 🧪 Alternative QA model (HuggingFace)

---

## 🧱 Tech Stack

### Backend

* FastAPI
* ChromaDB (Vector DB)
* Sentence Transformers (`BAAI/bge-small-en`)
* Groq API (LLaMA 3.1)
* HuggingFace Transformers

### Frontend

* HTML + CSS + JS
* Floating chatbot UI
* Streaming response effect

---

## 📂 Project Structure

```
project/
│
├── main.py              # FastAPI server
├── rag.py               # RAG pipeline logic
├── data/
│   └── attendmate.txt   # Knowledge base
├── .env                 # API keys
├── templates
    └── index.html         # Frontend UI
```

---

## ⚙️ How It Works

### 1. Document Processing

* Text file is split into chunks
* Each chunk is embedded using Sentence Transformers
* Stored in ChromaDB per session

### 2. Query Flow

1. User sends query
2. Relevant chunks are retrieved
3. Context is passed to LLM (Groq)
4. Answer is generated strictly from context

---

## 🔌 API Endpoints

### 🧠 Chat with LLM (Groq)

```
POST /chat/groq
```

**Request:**

```json
{
  "query": "What is attendance policy?",
  "file_name": "data/attendmate.txt",
  "session_id": "student"
}
```

**Response:**

```json
{
  "answer": "..."
}
```

---

### 📊 QA Model (Alternative)

```
POST /chat/qa
```

Returns answer + confidence score using RoBERTa.

---

### 🔄 Reset Session

```
POST /reset
```

Clears stored embeddings for a session.

---

## 🧠 RAG Pipeline

* Embedding Model: `BAAI/bge-small-en`
* Vector DB: ChromaDB
* Similarity Threshold: `0.6`
* Top-K Results: `3`

Only relevant chunks are used → avoids hallucination.

---

## 💻 Frontend Integration

The chatbot UI is a **floating widget** that:

* Opens on click
* Streams responses character-by-character
* Is draggable across screen
* Uses fetch API to call backend

👉 Full UI code included here:


---

## ▶️ Setup Instructions

### 1. Clone Repo

```bash
git clone <https://github.com/omkar3311/Chatbot.git>
cd project
```

### 2. Install Dependencies

```bash
pip install fastapi uvicorn chromadb sentence-transformers transformers python-dotenv groq
```

### 3. Add API Key

Create `.env` file:

```
API_KEY=your_groq_api_key
```

### 4. Run Server

```bash
uvicorn main:app --reload
```

Open API Docs:
```bash
📘 http://127.0.0.1:8000/docs
```
---

## ⚠️ Limitations

* Works with `.txt` files only (currently)
* No authentication (add before production)
* In-memory session storage (not persistent)

---

## 🚀 Future Improvements

* 📄 PDF / DOCX support
* 🗄️ Persistent vector DB
* 🔐 Authentication system
* 🌐 Deploy with Docker
* 🎨 UI themes (dark mode)
* 🧠 Multi-document support

---

## 📌 Why This Project Matters

This is not just a chatbot.

It demonstrates:

* Real-world RAG architecture
* LLM integration in production
* Full-stack AI system design

This is exactly the kind of system used in:

* AI customer support
* Internal knowledge assistants
* SaaS AI features

---

## 👨‍💻 **Author**

**Omkar Waghmare**  
Engineering in Computer Science | Aspiring Data Scientist
