# Enterprise Financial RAG System

## Project Overview

Enterprise Financial RAG System is an AI-powered financial research report generator that combines Retrieval-Augmented Generation (RAG) with Large Language Models to produce accurate financial reports from company annual reports.

The system uses FAISS vector search, Sentence Transformers embeddings, FlashRank reranking, and Gemini 2.5 Flash for report generation.

---

## Features

- Financial document ingestion
- PDF processing
- Intelligent chunking
- Vector embeddings
- FAISS vector database
- Semantic retrieval
- FlashRank reranking
- Gemini report generation
- CRUD document management
- Guardrails for query filtering
- PDF report export
- Streamlit web interface

---

## Technology Stack

### Frontend
- Streamlit

### Embedding Model
- all-MiniLM-L6-v2

### Vector Database
- FAISS

### Reranker
- FlashRank

### LLM
- Gemini 2.5 Flash

### Programming Language
- Python

---

## System Architecture

User Query
↓
Streamlit UI
↓
Guardrails
↓
Sentence Transformer
↓
FAISS Retrieval
↓
FlashRank Reranking
↓
Top-K Context Selection
↓
Gemini 2.5 Flash
↓
Financial Report

---

## Project Structure

```text
enterprise-financial-rag/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   └── annual_reports/
│
├── reports/
│
├── prompts/
│
├── src/
│   ├── ingest.py
│   ├── build_index.py
│   ├── report_generator.py
│   ├── retriever.py
│   ├── document_manager.py
│   ├── guardrails.py
│   ├── pdf_generator.py
│
├── vector_store/
│   ├── chunks.json
│   └── faiss_index.bin
```

---

## Installation

### Clone Repository

```bash
git clone <github-repository-url>
cd enterprise-financial-rag
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create `.env`

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

## Run Project

### Build Vector Index

```bash
python src/build_index.py
```

### Launch Application

```bash
streamlit run app.py
```

---

## RAG Pipeline

### Step 1
User enters financial research query.

### Step 2
Query converted into embeddings.

### Step 3
FAISS retrieves relevant chunks.

### Step 4
FlashRank reranks retrieved chunks.

### Step 5
Top-ranked chunks become context.

### Step 6
Gemini generates final report.

### Step 7
Report exported as PDF.

---

## Open Source Libraries

- Streamlit
- FAISS
- Sentence Transformers
- FlashRank
- Google Generative AI
- PyPDF2
- NumPy
- Python Dotenv

---

## Future Enhancements

- Multi-document comparison
- Financial charts
- Advanced analytics dashboard
- Hybrid search
- Citation generation
- Cloud deployment

---

## Author

swapna 


Enterprise Financial RAG System
The complete dataset used during development contained 5000+ pages of annual reports. Due to submission size limitations, only sample documents are included.
## Video Presentation

Video Demonstration Link:

https://drive.google.com/file/d/1JZm1JjhnkBT4IQIt-fh3TyQVcKH9NEmg/view?usp=drivesdk


The video explains:
- Application overview and purpose
- System prompt used
- RAG implementation
- How RAG improves the application
- Why RAG was selected for this project
