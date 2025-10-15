"""
MODULE 1 EXIT CRITERIA TEST
Unit test for /health endpoint - must return 200
"""

import pytest
from fastapi.testclient import TestClient
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import app

client = TestClient(app)


def test_health_endpoint_returns_200():
    """MODULE 1 Exit Criteria: /health returns 200"""
    response = client.get("/health")
    assert response.status_code == 200


def test_health_endpoint_structure():
    """Verify health endpoint returns correct structure"""
    response = client.get("/health")
    data = response.json()
    
    assert "status" in data
    assert data["status"] == "healthy"
    assert "version" in data
    assert "module" in data
    assert "qdrant_url" in data
    assert "collection_name" in data


def test_root_endpoint():
    """Test root endpoint returns API info"""
    response = client.get("/")
    assert response.status_code == 200
    
    data = response.json()
    assert "message" in data
    assert "phase" in data
    assert "endpoints" in data
