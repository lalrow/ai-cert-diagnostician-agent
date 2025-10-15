"""
MODULE 3: LangGraph State Definition
State for the quiz evaluation agent
"""

from typing import TypedDict, List, Dict, Optional
from pydantic import BaseModel


class QuizQuestion(BaseModel):
    """Single quiz question with choices"""
    question: str
    choices: List[str]  # ["A: ...", "B: ...", "C: ...", "D: ..."]
    correct_answer: str  # "A", "B", "C", or "D"


class QuizAnswer(BaseModel):
    """User's answer to a quiz question"""
    question: str
    selected_answer: str  # "A", "B", "C", or "D"


class EvaluationResult(BaseModel):
    """Evaluation result for a single question"""
    question: str
    selected_answer: str
    correct_answer: str
    score: float  # 0.0 to 1.0
    feedback: str
    context_excerpt: str


class AgentState(TypedDict):
    """
    MODULE 3: State for quiz evaluation agent
    Tracks questions, answers, and evaluation results
    """
    questions: List[Dict]  # List of questions with choices
    user_answers: List[Dict]  # User's selected answers
    
    retrieved_contexts: List[str]  # Retrieved context for each question
    
    evaluations: List[Dict]  # Evaluation results
    aggregate_score: float  # Average score across all questions
