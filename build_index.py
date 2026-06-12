import json
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
import os

print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

VECTOR_PATH = "vector_store/faiss_index.bin"
CHUNKS_PATH = "vector_store/chunks.json"

print("Loading chunks...")

if not os.path.exists(CHUNKS_PATH):
    raise Exception("chunks.json not found! Run ingest first.")

with open(CHUNKS_PATH, "r", encoding="utf-8") as f:
    chunks = json.load(f)

if not chunks:
    raise Exception("chunks.json is empty")

texts = [chunk.get("text", "") for chunk in chunks]

print(f"Generating embeddings for {len(texts)} chunks...")

embeddings = model.encode(
    texts,
    batch_size=32,
    show_progress_bar=True
)

embeddings = np.array(embeddings).astype("float32")

dimension = embeddings.shape[1]

print("Creating FAISS index...")

index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

faiss.write_index(index, VECTOR_PATH)

print("\n--------------------------------")
print("Index Created Successfully")
print("Total Vectors:", index.ntotal)
print("--------------------------------")