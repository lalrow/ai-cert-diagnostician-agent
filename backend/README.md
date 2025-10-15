# Foundational Skill Diagnostician Agent - Backend

AI-powered 5-question quiz system using LangGraph, RAG, Qdrant, and FastAPI.

## Phase 1 - Modules

- [x] MODULE 1: Environment & Scaffold
- [ ] MODULE 2: PDF Loader & Qdrant
- [ ] MODULE 3: LangGraph RAG Agent
- [ ] MODULE 4: FastAPI API Layer  
- [ ] MODULE 5: Next.js Frontend

## Setup

1. Create virtual environment and install dependencies:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Set up environment variables:
```bash
cp .env.example .env
# Add your OPENAI_API_KEY
```

3. Start Qdrant (Docker):
```bash
docker run -p 6333:6333 qdrant/qdrant
```

4. Run the API:
```bash
uvicorn main:app --reload
```

## Testing

```bash
pytest tests/test_health.py
```

## Version Requirements

Matching AIE8 Sessions 7-10:
- Python: 3.10-3.11
- FastAPI: 0.111.0
- LangGraph: 0.1.19
- LangChain: 0.2.11
- Qdrant: 1.9.2
- OpenAI: 1.40.0
- RAGAS: 0.1.12
