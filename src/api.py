from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
from src.rag_service import initialize_rag
from src.retriever import retrieve_chunks
from src.generator import generate_answer
from src.logger import logger

app =FastAPI(
    title ="Employee Handbook RAG API",
    description="RAG API For For querying the Handbook",
    version ="1.0.0"
)

class QuestionRequest(BaseModel):
    question:str =Field(
        ...,
        min_length=3,
        description="Question Related to the employee Handbook"
    )

class AnswerResponse(BaseModel):
    question:str
    answer:str

logger.info("Starting Employee Handbook RAG API")

index, chunks = initialize_rag()

logger.info("RAG Pipeline initialize Successfully...!")

@app.get("/health")
def health_check():
    logger.info("Health check requested")
    return {
        "status":"healthy"
    }

@app.post("/ask",response_model=AnswerResponse)
def ask_question(request:QuestionRequest):
    try:
        logger.info("Question recived:%s",request.question)
        retrieved_chunks,distance = retrieve_chunks(
        request.question,
        index,
        chunks,
        top_k=3
        )
        logger.info(
            "Retrived %d chunks for question",len(retrieved_chunks)
        )
        if not retrieved_chunks:
            logger.warning("NO Relavent chunks are found..")
            raise HTTPException(
                status_code=404,
                detail ="No Relevant information found in employee Handbook."
            )

        answer =generate_answer(
        request.question,
        retrieved_chunks
        )
        logger.info("Answer Generated Successfully...")   
        return AnswerResponse(
            question=request.question,
            answer=answer
        )
    except HTTPException:
        raise

    except Exception:
        logger.exception(
            "Error while processing question through / ask endpoint"
        )
        raise HTTPException(
            status_code= 500,
            detail="Internal server Error while processing question"
        )