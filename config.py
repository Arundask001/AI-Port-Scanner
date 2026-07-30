import os
import sqlite3
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# File path constants
DB_PATH = "scan_memory.db"
CHROMA_DIR = "./chroma_cve_db"

# 1. Initialize SQLite Memory DB (Long-Term Memory)
def init_sqlite_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scan_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            target TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            summary TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

init_sqlite_db()

# 2. Initialize Chroma Vector Database with local HuggingFace Embeddings (100% Free RAG)
try:
    from langchain_huggingface import HuggingFaceEmbeddings
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
except ImportError:
    from langchain_community.embeddings import HuggingFaceEmbeddings
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

try:
    from langchain_chroma import Chroma
except ImportError:
    from langchain_community.vectorstores import Chroma

vector_db = Chroma(
    collection_name="cve_knowledge_base",
    embedding_function=embeddings,
    persist_directory=CHROMA_DIR
)