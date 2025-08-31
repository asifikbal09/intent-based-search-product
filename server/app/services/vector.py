import os
import faiss
import numpy as np
from typing import List
from app.config import FAISS_INDEX_PATH, FAISS_IDS_PATH

_index = None
_ids = None

def load_index():
    global _index, _ids
    if os.path.exists(FAISS_INDEX_PATH) and os.path.exists(FAISS_IDS_PATH):
        _index = faiss.read_index(FAISS_INDEX_PATH)
        _ids = np.load(FAISS_IDS_PATH, allow_pickle=True)
    else:
        _index = None
        _ids = None

def is_ready() -> bool:
    return _index is not None and _ids is not None and _index.ntotal > 0

def save_index(index, ids):
    os.makedirs(os.path.dirname(FAISS_INDEX_PATH), exist_ok=True)
    faiss.write_index(index, FAISS_INDEX_PATH)
    np.save(FAISS_IDS_PATH, ids, allow_pickle=True)

def build_index(vectors: np.ndarray, asins: List[str]):
    dim = vectors.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(vectors.astype("float32"))
    ids = np.array(asins, dtype=object)
    save_index(index, ids)

def search_top_k(query_vec: np.ndarray, k: int = 10) -> List[str]:
    if not is_ready():
        load_index()
    if not is_ready():
        return []
    D, I = _index.search(query_vec.reshape(1, -1).astype("float32"), k)
    idxs = I[0].tolist()
    return [str(_ids[i]) for i in idxs if i != -1]
