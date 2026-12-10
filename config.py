import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_DIR = os.path.join(BASE_DIR, "data")

CHROMA_DB_PATH = os.path.join(DATA_DIR, "chroma_db")

MODEL_NAME = "llama3.2:3b"

EMBEDDING_MODEL = "all-MiniLM-L6-v2"

CHUNK_SIZE = 500

CHUNK_OVERLAP = 50

TOP_K = 5

os.makedirs(DATA_DIR, exist_ok=True)