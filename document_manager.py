import os
import json
import numpy as np
import faiss
from PyPDF2 import PdfReader
from sentence_transformers import SentenceTransformer

# -----------------------------
# PATHS
# -----------------------------
VECTOR_PATH = "vector_store/faiss_index.bin"
CHUNKS_PATH = "vector_store/chunks.json"

os.makedirs("vector_store", exist_ok=True)

# -----------------------------
# MODEL
# -----------------------------
model = SentenceTransformer("all-MiniLM-L6-v2")
DIMENSION = model.get_sentence_embedding_dimension()


# -----------------------------
# LOAD OR INIT INDEX
# -----------------------------
def load_index():
    if os.path.exists(VECTOR_PATH):
        return faiss.read_index(VECTOR_PATH)
    return faiss.IndexFlatL2(DIMENSION)


# -----------------------------
# LOAD CHUNKS
# -----------------------------
def load_chunks():
    if os.path.exists(CHUNKS_PATH):
        with open(CHUNKS_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


# -----------------------------
# SAVE EVERYTHING
# -----------------------------
def save_all(index, chunks):
    faiss.write_index(index, VECTOR_PATH)

    with open(CHUNKS_PATH, "w", encoding="utf-8") as f:
        json.dump(chunks, f, indent=2)


# -----------------------------
# CHUNK TEXT
# -----------------------------
def create_chunks(text, size=500):
    words = text.split()
    return [
        " ".join(words[i:i + size])
        for i in range(0, len(words), size)
    ]


# -----------------------------
# ADD DOCUMENT
# -----------------------------
def add_document(pdf_path, doc_id):

    index = load_index()
    chunks = load_chunks()

    reader = PdfReader(pdf_path)

    new_chunks = []

    for page_num, page in enumerate(reader.pages):
        text = page.extract_text()

        if not text:
            continue

        for c in create_chunks(text):
            new_chunks.append({
                "doc_id": doc_id,
                "page": page_num,
                "text": c
            })

    if not new_chunks:
        raise Exception("No text extracted from PDF")

    texts = [c["text"] for c in new_chunks]

    embeddings = model.encode(texts)
    embeddings = np.array(embeddings).astype("float32")

    index.add(embeddings)
    chunks.extend(new_chunks)

    save_all(index, chunks)


# -----------------------------
# DELETE DOCUMENT
# -----------------------------
def delete_document(doc_id):

    chunks = load_chunks()
    index = load_index()

    filtered = [c for c in chunks if c.get("doc_id") != doc_id]

    if len(filtered) == len(chunks):
        raise Exception("Document ID not found")

    # rebuild index safely
    index = faiss.IndexFlatL2(DIMENSION)

    if filtered:
        texts = [c["text"] for c in filtered]

        embeddings = model.encode(texts)
        embeddings = np.array(embeddings).astype("float32")

        index.add(embeddings)

    save_all(index, filtered)


# -----------------------------
# UPDATE DOCUMENT
# -----------------------------
def update_document(pdf_path, doc_id):
    delete_document(doc_id)
    add_document(pdf_path, doc_id)