"""
MODULE 3: LangGraph Agent Graph
Compiles and executes the quiz evaluation workflow
"""

import logging
from dotenv import load_dotenv
from langgraph.graph import StateGraph, END
from state import AgentState
from nodes import RetrieverNode, EvaluatorNode

load_dotenv()

logger = logging.getLogger(__name__)


def create_quiz_evaluation_graph():
    """
    MODULE 3 EXIT CRITERIA: Create LangGraph for quiz evaluation
    
    Returns:
        Compiled graph that can evaluate quiz answers
    """
    retriever = RetrieverNode()
    evaluator = EvaluatorNode()
    
    workflow = StateGraph(AgentState)
    
    workflow.add_node("retrieve", retriever)
    workflow.add_node("evaluate", evaluator)
    
    workflow.set_entry_point("retrieve")
    workflow.add_edge("retrieve", "evaluate")
    workflow.add_edge("evaluate", END)
    
    graph = workflow.compile()
    
    logger.info("Quiz evaluation graph compiled successfully")
    
    return graph


def evaluate_mcq_set(questions: list, answers: list) -> dict:
    """
    MODULE 3 EXIT CRITERIA: Evaluate a set of multiple-choice questions
    
    Args:
        questions: List of question dicts with 'question', 'choices', 'correct_answer'
        answers: List of answer dicts with 'question', 'selected_answer'
    
    Returns:
        dict with 'results' (list of evaluations) and 'avg_score'
    """
    logger.info(f"Evaluating {len(questions)} questions")
    
    graph = create_quiz_evaluation_graph()
    
    initial_state = {
        "questions": questions,
        "user_answers": answers,
        "retrieved_contexts": [],
        "evaluations": [],
        "aggregate_score": 0.0
    }
    
    final_state = graph.invoke(initial_state)
    
    return {
        "results": final_state["evaluations"],
        "avg_score": final_state["aggregate_score"]
    }


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    
    test_questions = [
        {
            "question": "What is photosynthesis?",
            "choices": [
                "A: The process plants use to make food from sunlight",
                "B: The process of breathing",
                "C: The process of sleeping",
                "D: The process of eating"
            ],
            "correct_answer": "A"
        }
    ]
    
    test_answers = [
        {
            "question": "What is photosynthesis?",
            "selected_answer": "A"
        }
    ]
    
    result = evaluate_mcq_set(test_questions, test_answers)
    
    print("\n✅ Graph Test Results:")
    print(f"Average Score: {result['avg_score']:.2f}")
    print(f"\nFeedback: {result['results'][0]['feedback']}")
