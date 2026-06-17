# AWS Customer Agreement RAG Assistant

A Retrieval-Augmented Generation (RAG) application that answers questions about the AWS Customer Agreement using semantic search and Google Gemini.

## Features

* PDF ingestion and chunking
* Semantic search using FAISS vector database
* HuggingFace sentence embeddings
* Gemini-powered answer generation
* FastAPI backend
* SQLite query logging
* Analytics dashboard
* Streamlit frontend

---

## Tech Stack

### Frontend

* Streamlit

### Backend

* FastAPI
* Pydantic

### RAG Components

* LangChain
* FAISS
* HuggingFace Embeddings (`all-MiniLM-L6-v2`)

### LLM

* Google Gemini

### Database

* SQLite

---

## Project Structure

```text
AI_Dev_Assignment/
│
├── backend/
│   ├── main.py
│   ├── rag.py
│   ├── database.py
│   └── models.py
│
├── frontend/
│   └── app.py
│
├── data/
│   └── aws_customer_agreement.pdf
│
├── vectorstore/
│
├── logs.db
├── requirements.txt
└── README.md
```

---

## Architecture

```text
User Query
     │
     ▼
FastAPI (/ask)
     │
     ▼
FAISS Similarity Search
     │
     ▼
Top Matching Chunks
     │
     ▼
Google Gemini
     │
     ▼
Answer + Sources
     │
     ▼
SQLite Logging
     │
     ▼
Analytics Dashboard
```

---

## Setup

### 1. Clone Repository

```bash
git clone <repository-url>
cd AI_Dev_Assignment
```

---

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate:

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure Gemini API Key

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

You can generate a Gemini API key from:

https://aistudio.google.com/

---

### 5. Ingest the Document

Start the FastAPI server:

```bash
uvicorn backend.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

Run:

```text
POST /ingest
```

This will:

* Load the AWS Customer Agreement PDF
* Create chunks
* Generate embeddings
* Build the FAISS vector store

---

### 6. Start Frontend

```bash
streamlit run frontend/app.py
```

Open:

```text
http://localhost:8501
```

---

## API Endpoints

### POST /ingest

Processes and embeds the AWS Customer Agreement PDF.

Response:

```json
{
  "message": "Document ingested successfully",
  "chunks_created": 82
}
```

---

### POST /ask

Accepts a user question and returns an answer with source snippets.

Request:

```json
{
  "query": "What happens after termination?"
}
```

Response:

```json
{
  "answer": "...",
  "sources": [
    {
      "snippet": "...",
      "score": 0.92
    }
  ]
}
```

---

### GET /analytics

Returns usage statistics.

Response:

```json
{
  "total_queries": 10,
  "avg_latency": 2.5,
  "failed_queries": 1,
  "top_questions": [
    {
      "question": "What happens after termination?",
      "count": 3
    }
  ]
}
```

---

## Edge Cases Handled

* Empty queries
* Missing vector store
* Missing Gemini API key
* Invalid document ingestion state
* API failure handling

---

## Notes

This project is built around the AWS Customer Agreement document provided in the assessment instructions. All answers are generated using Retrieval-Augmented Generation (RAG) and are grounded in the document content retrieved from the FAISS vector database.

Gemini API keys are not included in this repository. A valid `GEMINI_API_KEY` must be supplied through a local `.env` file.

The assessment specifies a single fixed data source (AWS Customer Agreement PDF). Therefore, the application is designed around this document and does not support arbitrary PDF uploads. The /ingest endpoint processes and embeds the provided AWS Customer Agreement document into the vector store. Once ingestion is completed, the document remains available for all subsequent queries.
