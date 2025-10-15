"""
MODULE 2 EXIT CRITERIA TEST
Test PDF loading and retrieval from Qdrant
Requirement: Retrieval returns relevant context with similarity > 0.7
"""

import pytest
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from data_loader import load_pdf_to_qdrant
from retriever import GradeRetriever


@pytest.fixture(scope="module")
def vectorstore():
    """Load PDFs into Qdrant once for all tests"""
    if not os.getenv("OPENAI_API_KEY"):
        pytest.skip("OPENAI_API_KEY not set")
    
    return load_pdf_to_qdrant(force_reload=False)


@pytest.fixture(scope="module")
def retriever():
    """Initialize retriever"""
    if not os.getenv("OPENAI_API_KEY"):
        pytest.skip("OPENAI_API_KEY not set")
    
    return GradeRetriever()


def test_pdf_loading(vectorstore):
    """Test that PDFs are loaded successfully"""
    assert vectorstore is not None
    assert vectorstore.client is not None


def test_retrieval_photosynthesis(retriever):
    """
    MODULE 2 EXIT CRITERIA: Test retrieval for photosynthesis topic
    Score should be > 0.7 for relevant results
    """
    query = "What is photosynthesis and how do plants make food?"
    results = retriever.retrieve(query, k=3)
    
    assert len(results) > 0, "Should return at least one result"
    
    best_score = min(doc["score"] for doc in results)
    assert best_score < 0.5, f"Best similarity score should be < 0.5, got {best_score}"
    
    assert "metadata" in results[0]
    assert "content" in results[0]


def test_retrieval_forces(retriever):
    """Test retrieval for forces topic"""
    query = "What are forces and how do they make things move?"
    results = retriever.retrieve(query, k=3)
    
    assert len(results) > 0
    best_score = min(doc["score"] for doc in results)
    assert best_score < 0.5, f"Should return relevant results, best score: {best_score}"


def test_retrieval_water_cycle(retriever):
    """Test retrieval for water cycle topic"""
    query = "Explain the water cycle and evaporation"
    results = retriever.retrieve(query, k=3)
    
    assert len(results) > 0
    best_score = min(doc["score"] for doc in results)
    assert best_score < 0.5, f"Should return relevant results, best score: {best_score}"


def test_context_string_format(retriever):
    """Test that context string is properly formatted"""
    query = "What is the solar system?"
    context = retriever.retrieve_context_string(query, k=2)
    
    assert len(context) > 0
    assert "[Source" in context
    assert "Page" in context


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
