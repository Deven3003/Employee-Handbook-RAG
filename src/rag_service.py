from pathlib import Path

from src.loader import load_pdf
from src.chunker import create_chunks
from src.embeddings import create_embeddings
from src.vector_store import create_faiss_index
from src.logger import logger

logger.info("RAG-service Loaded")

BASE_DIR =Path(__file__).resolve().parent.parent
#pdf_path ="../data/documents/DKT-Employee-Handbook-12.23.pdf"
pdf_path =BASE_DIR / "data" / "documents" / "DKT-Employee-Handbook-12.23.pdf"

def initialize_rag():
    text = load_pdf(pdf_path)
    logger.info("PDF loaded Successfully")
    
    chunks = create_chunks(text)
    logger.info("Chunks created Successfully...!")     

    embeddings = create_embeddings(chunks)
    logger.info("Embeddings created Successfully.....!!!!")

    logger.info("Total Charecters :%d: Total chunks :%d: Total Embeddings :%d: Vector Dimensions:%d:",len(text),len(chunks),len(embeddings),len(embeddings[0]))

    index =create_faiss_index(embeddings)
    logger.info("FAISS Index created Successfully....!!!!!")
    logger.info("FAISS vectors :%d:",index.ntotal)

    return index, chunks