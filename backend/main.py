"""
MODULE 1: FastAPI Main Application
Foundational Skill Diagnostician Agent - Health Check Endpoint
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from pydantic import BaseModel
from typing import List
import os
import logging
from graph import evaluate_mcq_set

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Foundational Skill Diagnostician Agent",
    description="5-question multiple-choice quiz system using RAG and LangGraph",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health_check():
    """
    MODULE 1 EXIT CRITERIA: Health check endpoint
    
    Returns:
        dict: Status 200 with API version and configuration info
    """
    return {
        "status": "healthy",
        "version": "0.1.0",
        "module": "MODULE 1 - Environment & Scaffold",
        "qdrant_url": os.getenv("QDRANT_URL", "http://localhost:6333"),
        "collection_name": os.getenv("QDRANT_COLLECTION_NAME", "grade3_science"),
    }


@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Foundational Skill Diagnostician Agent API",
        "phase": "Phase 1 - Minimal Working Product",
        "endpoints": {
            "health": "/health",
            "docs": "/docs",
            "quiz": "/api/quiz"
        }
    }



class QuizQuestion(BaseModel):
    """Quiz question model"""
    question: str
    choices: List[str]
    correct_answer: str


class QuizAnswer(BaseModel):
    """User answer model"""
    question: str
    selected_answer: str


class QuizRequest(BaseModel):
    """Request model for quiz evaluation"""
    questions: List[QuizQuestion]
    answers: List[QuizAnswer]


class QuizResponse(BaseModel):
    """Response model for quiz evaluation"""
    results: List[dict]
    avg_score: float


@app.post("/api/quiz", response_model=QuizResponse)
async def evaluate_quiz(request: QuizRequest):
    """
    MODULE 4 EXIT CRITERIA: Quiz evaluation endpoint
    
    Evaluates user answers using RAG and LangGraph
    Returns per-question feedback and aggregate score
    """
    try:
        logger.info(f"Received quiz with {len(request.questions)} questions")
        
        questions = [q.model_dump() for q in request.questions]
        answers = [a.model_dump() for a in request.answers]
        
        result = evaluate_mcq_set(questions, answers)
        
        logger.info(f"Quiz evaluated: avg_score={result['avg_score']:.2f}")
        
        return QuizResponse(
            results=result['results'],
            avg_score=result['avg_score']
        )
    
    except Exception as e:
        logger.error(f"Error evaluating quiz: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=os.getenv("HOST", "0.0.0.0"),
        port=int(os.getenv("PORT", 8000)),
        reload=True
    )
