import pickle, os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

MODEL = SentenceTransformer("all-MiniLM-L6-v2")
INDEX_PATH = "memory.pkl"

def load_memory():
    if os.path.exists(INDEX_PATH):
        with open(INDEX_PATH, "rb") as f:
            return pickle.load(f)
    return {"index": faiss.IndexFlatIP(384), "texts": []}

def save_memory(mem):
    with open(INDEX_PATH, "wb") as f:
        pickle.dump(mem, f)

def embed(text: str) -> np.ndarray:
    vec = MODEL.encode([text], normalize_embeddings=True)
    return vec.astype("float32")

def retrieve(query: str, threshold=0.85):
    mem = load_memory()
    if mem["index"].ntotal == 0:
        return None
    vec = embed(query)
    scores, idxs = mem["index"].search(vec, k=1)
    if scores[0][0] >= threshold:
        return mem["texts"][idxs[0][0]]
    return None

def store(query: str, answer: str):
    mem = load_memory()
    vec = embed(query)
    mem["index"].add(vec)
    mem["texts"].append(f"Q: {query}\nA: {answer}")
    save_memory(mem)