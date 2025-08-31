import os
from transformers import AutoTokenizer, AutoModel
import torch
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Device (CPU-only)
device = torch.device("cpu")

# Embedding model from .env
MODEL_NAME = os.getenv("EMBED_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
print(f"[INFO] Using embedding model: {MODEL_NAME}")

# Load tokenizer and model
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModel.from_pretrained(MODEL_NAME).to(device)

def embed_text(text: str):
    """Generate embedding vector for a single string."""
    inputs = tokenizer(text, padding=True, truncation=True, return_tensors="pt").to(device)
    with torch.no_grad():
        outputs = model(**inputs)
    # Mean pooling over token embeddings
    embeddings = outputs.last_hidden_state.mean(dim=1)
    return embeddings.cpu().numpy().astype("float32")
