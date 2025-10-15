"""Test script for MODULE 4 - FastAPI quiz endpoint"""

import requests
import json

test_request = {
    "questions": [
        {
            "question": "What do plants need to make food through photosynthesis?",
            "choices": [
                "A: Sunlight, water, and carbon dioxide",
                "B: Only water",
                "C: Only sunlight",
                "D: Soil and rocks"
            ],
            "correct_answer": "A"
        }
    ],
    "answers": [
        {
            "question": "What do plants need to make food through photosynthesis?",
            "selected_answer": "A"
        }
    ]
}

response = requests.post(
    "http://localhost:8000/api/quiz",
    json=test_request
)

print(f"Status: {response.status_code}")
print(f"\nResponse:")
print(json.dumps(response.json(), indent=2))
