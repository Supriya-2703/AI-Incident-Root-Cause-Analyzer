# backend/rag_pipeline.py

from langchain.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = Chroma(
    persist_directory="./chroma_db",
    embedding_function=embedding
)

def store_logs(logs):

    db.add_texts(logs)

def search_similar(query):

    docs = db.similarity_search(query, k=2)

    return docs