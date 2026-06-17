from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from pathlib import Path
import os
import google.generativeai as genai
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

PDF_PATH = BASE_DIR / "data" / "aws_customer_agreement.pdf"

VECTORSTORE_PATH = BASE_DIR / "vectorstore"
load_dotenv()

#PDF parsing and chunking
def load_and_chunk_pdf():
    loader = PyPDFLoader(str(PDF_PATH))

    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(documents)

    

    return chunks

#vector embeddings

def create_vector_store(chunks):

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectorstore = FAISS.from_documents(
        chunks,
        embeddings
    )

    vectorstore.save_local(str(VECTORSTORE_PATH))


    return vectorstore

#storing vectors in FAISS

def load_vector_store():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    if not VECTORSTORE_PATH.exists():

        raise FileNotFoundError(
            "No document has been ingested yet"
    )

    db = FAISS.load_local(
    str(VECTORSTORE_PATH),
        embeddings,
        allow_dangerous_deserialization=True
    )

    return db

#search function to extract matching vectors with query from pdf 

def search_documents(query, k=4):

    db = load_vector_store()

    results = db.similarity_search_with_score(
        query,
        k=k
    )

    return results

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found in environment variables."
    )

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

#answering query

def answer_question(query):

    results = search_documents(query)

    context = "\n\n".join(
        [doc.page_content for doc, score in results]
    )


    prompt = f"""
You are an assistant answering questions about the AWS Customer Agreement.

Answer ONLY using the provided context.

If the context does not contain enough information to answer the question, reply exactly:

I could not find this information in the document.

Context:
{context}

Question:
{query}

Answer:
"""

    model = genai.GenerativeModel(
        "gemini-3-flash-preview"
    )

    response = model.generate_content(
        prompt
    )

    return {
    "answer": response.text,
    "sources": [
        {
            "snippet": doc.page_content[:300],
            "score": float(score)
        }
        for doc, score in results
    ]
}

def ingest_document():

    chunks = load_and_chunk_pdf()

    create_vector_store(chunks)

    return len(chunks)