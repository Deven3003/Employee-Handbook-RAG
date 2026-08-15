# Employee Handbook RAG System

A Retrieval-Augmented Generation (RAG) application that answers questions from an Employee Handbook.

## RAG Pipeline

PDF
→ Text Extraction
→ Chunking
→ Embeddings
→ FAISS Vector Search
→ Top-K Retrieval
→ Groq LLM
→ Final Answer

## Technologies

- Python
- PyPDF
- LangChain Text Splitters
- Sentence Transformers
- FAISS
- Groq API

## Embedding Model

all-MiniLM-L6-v2

Embedding dimension: 384

## Current Dataset

The project was tested using an Employee Handbook PDF.

The source PDF is intentionally not included in this repository.

Place the PDF at:

data/documents/DKT-Employee-Handbook-12.23.pdf

## Running the Project

Install dependencies:

```bash
pip install -r requirements.txt