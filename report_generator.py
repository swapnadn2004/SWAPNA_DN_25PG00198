import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from flashrank import Ranker, RerankRequest
import google.generativeai as genai
from dotenv import load_dotenv
import os

# ======================================
# ENV
# ======================================
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model_gemini = genai.GenerativeModel("gemini-2.5-flash")
model_embed = SentenceTransformer("all-MiniLM-L6-v2")

VECTOR_PATH = "vector_store/faiss_index.bin"
CHUNKS_PATH = "vector_store/chunks.json"

# ======================================
# SAFE LOADER (IMPORTANT FIX)
# ======================================
def load_vector_store():
    if not os.path.exists(VECTOR_PATH):
        raise Exception("FAISS index not found. Run build_index.py")

    if not os.path.exists(CHUNKS_PATH):
        raise Exception("chunks.json not found. Run ingestion first")

    index = faiss.read_index(VECTOR_PATH)

    with open(CHUNKS_PATH, "r", encoding="utf-8") as f:
        chunks = json.load(f)

    return index, chunks


# ======================================
# MAIN FUNCTION
# ======================================
def generate_report(query):

    try:
        # Load latest index every time (IMPORTANT FIX)
        index, chunks = load_vector_store()

        # --------------------------
        # 1. Query embedding
        # --------------------------
        query_embedding = model_embed.encode([query])
        query_embedding = np.array(query_embedding).astype("float32")

        # --------------------------
        # 2. FAISS search
        # --------------------------
        distances, indices = index.search(query_embedding, 10)

        retrieved = []

        for i in indices[0]:
            if i != -1 and i < len(chunks):
                retrieved.append({
                    "id": i,
                    "text": chunks[i]["text"]
                })

        if len(retrieved) == 0:
            return "❌ No relevant documents found in vector database."

        # --------------------------
        # 3. Reranking (FlashRank)
        # --------------------------
        ranker = Ranker()

        rerank_request = RerankRequest(
            query=query,
            passages=retrieved
        )

        reranked = ranker.rerank(rerank_request)

        # --------------------------
        # 4. Build context
        # --------------------------
        context_parts = []

        for item in reranked[:5]:
            context_parts.append(item["text"][:1000])

        context = "\n\n".join(context_parts)

        # --------------------------
        # 5. Prompt
        # --------------------------
        prompt = f"""
You are a Senior Financial Research Analyst.

Write a professional financial research report.

STRICT RULES:
- Use ONLY provided context
- Do NOT hallucinate information
- If data is missing, say "Not available in documents"

TOPIC:
{query}

CONTEXT:
{context}

FORMAT:

# Executive Summary
# Key Findings
# Detailed Analysis
# Business Impact
# Risks & Limitations
# Conclusion
"""

        # --------------------------
        # 6. Gemini Generation
        # --------------------------
        response = model_gemini.generate_content(prompt)

        return response.text

    except Exception as e:
        return f"""
❌ Report Generation Failed

Error:
{str(e)}

Possible fixes:
- Check GEMINI_API_KEY in .env
- Run build_index.py first
- Ensure vector_store files exist
"""