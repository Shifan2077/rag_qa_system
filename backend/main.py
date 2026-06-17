from fastapi import FastAPI, HTTPException
from .rag import answer_question, ingest_document
from .database import init_db, log_query, get_analytics
from .models import QueryRequest
from .rag import answer_question
import time

app = FastAPI()

init_db()

@app.get("/")
def home():
    
    return {"message": "RAG API Running"}

@app.post("/ask")
def ask_question(request: QueryRequest):

    try:

        start = time.time()

        result = answer_question(
            request.query
        )

        latency = time.time() - start

        answer_found = (
            "I could not find this information"
            not in result["answer"]
        )

        log_query(
            request.query,
            answer_found,
            latency
        )

        return result

    except Exception as e:

        return {
            "error": str(e)
        }

@app.get("/analytics")
def analytics():

    return get_analytics()


@app.post("/ingest")
def ingest():

    chunks_created = ingest_document()

    return {
        "message": "Document ingested successfully",
        "chunks_created": chunks_created
    }
