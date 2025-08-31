import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ---------------------------
# MongoDB
# ---------------------------
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DB_NAME = os.getenv("DB_NAME", "intent_search_db")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "products")

# ---------------------------
# FAISS
# ---------------------------
FAISS_INDEX_PATH = os.getenv("FAISS_INDEX_PATH", "storage/index.faiss")
FAISS_IDS_PATH = os.getenv("FAISS_IDS_PATH", "storage/ids.npy")

# ---------------------------
# Embedding Model
# ---------------------------
EMBED_MODEL = os.getenv("EMBED_MODEL", "sentence-transformers/all-MiniLM-L6-v2")

# ---------------------------
# Optional settings
# ---------------------------
LIMIT = int(os.getenv("LIMIT", 0))  # 0 = no limit
