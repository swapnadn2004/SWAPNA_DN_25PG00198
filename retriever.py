import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
import os

# -----------------------------
# Load model
# -----------------------------
model = SentenceTransformer("all-MiniLM-L6-v2")

VECTOR_PATH = "vector_store/faiss_index.bin"
CHUNKS_PATH = "vector_store/chunks.json"

# -----------------------------
# SAFE LOAD
# -----------------------------
if os.path.exists(VECTOR_PATH):
    index = faiss.read_index(VECTOR_PATH)
else:
    index = faiss.IndexFlatL2(384)

if os.path.exists(CHUNKS_PATH):
    with open(CHUNKS_PATH, "r", encoding="utf-8") as f:
        chunks = json.load(f)
else:
    chunks = []


# -----------------------------
# MAIN RETRIEVAL FUNCTION
# -----------------------------
def search(query, top_k=5):

    if not chunks:
        return []

    query_embedding = model.encode([query])
    query_embedding = np.array(query_embedding).astype("float32")

    distances, indices = index.search(query_embedding, top_k)

    results = []

    for i in indices[0]:
        if i != -1 and i < len(chunks):
            results.append(chunks[i])

    return results


# -----------------------------
# TEST MODE (optional)
# -----------------------------
if __name__ == "__main__":

    query = input("Enter query: ")

    results = search(query)

    print("\nTOP RESULTS\n")

    for r in results:
        print("=" * 80)
        print("Doc ID:", r.get("doc_id"))
        print("Page:", r.get("page"))
        print(r.get("text", "")[:500])