"""
MODULE 3: LangGraph Agent Nodes
Retriever Node and Evaluator Node
"""

import os
import logging
from typing import List
from qdrant_client import QdrantClient
from openai import OpenAI
from state import AgentState

logger = logging.getLogger(__name__)


class RetrieverNode:
    """Retrieve relevant context from Qdrant for each question"""
    
    def __init__(
        self,
        collection_name: str = None,
        qdrant_url: str = None,
        top_k: int = 3
    ):
        self.collection_name = collection_name or os.getenv("QDRANT_COLLECTION_NAME", "grade3_science")
        self.qdrant_url = qdrant_url or os.getenv("QDRANT_URL", "http://localhost:6333")
        self.top_k = top_k
        
        self.qdrant_client = QdrantClient(url=self.qdrant_url)
        self.openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    def retrieve_context(self, query: str) -> str:
        """Retrieve context for a single query"""
        response = self.openai_client.embeddings.create(
            model="text-embedding-3-small",
            input=[query]
        )
        query_vector = response.data[0].embedding
        
        search_results = self.qdrant_client.search(
            collection_name=self.collection_name,
            query_vector=query_vector,
            limit=self.top_k
        )
        
        context_parts = []
        for i, result in enumerate(search_results, 1):
            text = result.payload.get("text", "")
            booklet = result.payload.get("booklet", "Unknown")
            page = result.payload.get("page", "?")
            
            context_parts.append(
                f"[Source {i}: {booklet}, Page {page}]\n{text}"
            )
        
        return "\n\n---\n\n".join(context_parts)
    
    def __call__(self, state: AgentState) -> AgentState:
        """Retrieve context for all questions"""
        logger.info(f"Retrieving context for {len(state['questions'])} questions")
        
        contexts = []
        for question_data in state['questions']:
            question = question_data['question']
            context = self.retrieve_context(question)
            contexts.append(context)
            logger.debug(f"Retrieved context for: {question[:50]}...")
        
        state['retrieved_contexts'] = contexts
        return state


class EvaluatorNode:
    """Evaluate user answers using LLM with retrieved context"""
    
    def __init__(self, model: str = "gpt-4o-mini"):
        self.model = model
        self.openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    def evaluate_single(
        self,
        question: str,
        choices: List[str],
        correct_answer: str,
        user_answer: str,
        context: str
    ) -> dict:
        """Evaluate a single question-answer pair"""
        
        is_correct = user_answer.upper() == correct_answer.upper()
        score = 1.0 if is_correct else 0.0
        
        prompt = f"""You are a helpful Grade 3 science tutor. A student just answered a quiz question.

Question: {question}

Choices:
{chr(10).join(choices)}

Correct Answer: {correct_answer}
Student's Answer: {user_answer}

Relevant Context from Curriculum:
{context}

Based on the context, provide brief, encouraging feedback (1-2 sentences) for the student.
- If correct: Praise them and reinforce the key concept.
- If incorrect: Gently explain why and point them to the right answer using the context.

Keep it simple and friendly for a Grade 3 student."""
        
        response = self.openai_client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a friendly Grade 3 science tutor."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=150
        )
        
        feedback = response.choices[0].message.content.strip()
        
        context_excerpt = context[:200] + "..." if len(context) > 200 else context
        
        return {
            "question": question,
            "selected_answer": user_answer,
            "correct_answer": correct_answer,
            "score": score,
            "feedback": feedback,
            "context_excerpt": context_excerpt
        }
    
    def __call__(self, state: AgentState) -> AgentState:
        """Evaluate all questions"""
        logger.info(f"Evaluating {len(state['questions'])} questions")
        
        evaluations = []
        total_score = 0.0
        
        for i, (question_data, answer_data, context) in enumerate(zip(
            state['questions'],
            state['user_answers'],
            state['retrieved_contexts']
        )):
            result = self.evaluate_single(
                question=question_data['question'],
                choices=question_data.get('choices', []),
                correct_answer=question_data['correct_answer'],
                user_answer=answer_data['selected_answer'],
                context=context
            )
            
            evaluations.append(result)
            total_score += result['score']
            
            logger.info(f"Question {i+1}: Score={result['score']:.1f}")
        
        avg_score = total_score / len(state['questions']) if state['questions'] else 0.0
        
        state['evaluations'] = evaluations
        state['aggregate_score'] = avg_score
        
        logger.info(f"Average score: {avg_score:.2f}")
        
        return state
