from pypdf import PdfReader
import os
import json

PDF_FOLDER = "data/annual_reports"

all_chunks = []

CHUNK_SIZE = 1000

for file in os.listdir(PDF_FOLDER):

    if file.endswith(".pdf"):

        pdf_path = os.path.join(PDF_FOLDER, file)

        print(f"Processing {file}")

        reader = PdfReader(pdf_path)

        for page_num, page in enumerate(reader.pages):

            text = page.extract_text()

            if text and text.strip():

                for i in range(0, len(text), CHUNK_SIZE):

                    chunk = text[i:i + CHUNK_SIZE]

                    all_chunks.append({
                        "document": file,
                        "page": page_num + 1,
                        "text": chunk
                    })

with open("vector_store/chunks.json", "w", encoding="utf-8") as f:
    json.dump(all_chunks, f, ensure_ascii=False)

print("\nTotal Chunks Saved:", len(all_chunks))