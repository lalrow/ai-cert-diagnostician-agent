# 🎯 Foundational Skill Diagnostician Agent

AI-powered 5-question quiz system using LangGraph, RAG, Qdrant, FastAPI, and Next.js.

**Phase 1 - Minimal Working Product** ✅ COMPLETE

## 🏗️ Architecture

- **Backend**: FastAPI + LangGraph + Qdrant + OpenAI
- **Frontend**: Next.js 14 + React 18 + TypeScript
- **Vector DB**: Qdrant (running in Docker)
- **Data**: 10 Grade 3 Science PDF booklets (80 embedded chunks)

## ✨ Features

- 5 multiple-choice questions on Grade 3 Science topics
- RAG-powered context retrieval from curriculum materials
- LangGraph agent workflow for answer evaluation
- Personalized AI feedback for each question
- Real-time score calculation
- Clean, responsive UI

## 📋 Prerequisites

- Python 3.10-3.11
- Node.js 18+
- Docker (for Qdrant)
- OpenAI API Key

## 🚀 Quick Start

### 1. Start Qdrant

```bash
docker run -d -p 6333:6333 --name qdrant qdrant/qdrant
```

### 2. Setup Backend

```bash
cd backend

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY

# Load PDFs into Qdrant (one-time setup)
python data_loader.py

# Start FastAPI server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at: http://localhost:8000

### 3. Setup Frontend

```bash
cd frontend

# Install dependencies
npm install

# Start Next.js development server
npm run dev
```

Frontend will be available at: http://localhost:3000

## 🧪 Testing

### Test Backend API

```bash
cd backend
source .venv/bin/activate

# Test health endpoint
curl http://localhost:8000/health

# Test quiz endpoint
python test_api.py
```

### Test Frontend

Open browser to http://localhost:3000 and complete the 5-question quiz!

## 📊 Phase 1 Modules

- ✅ **MODULE 1**: Environment & Scaffold (FastAPI + health check)
- ✅ **MODULE 2**: PDF Loader & Qdrant (10 booklets, 80 chunks)
- ✅ **MODULE 3**: LangGraph RAG Agent (retrieval + evaluation)
- ✅ **MODULE 4**: FastAPI API Layer (`/api/quiz` endpoint)
- ✅ **MODULE 5**: Next.js Frontend (5-question MCQ interface)

## 🎓 Sample Quiz Topics

1. Photosynthesis
2. Earthquakes  
3. Solar Eclipse
4. Saturn (Planets)
5. Simple Machines

## 📁 Project Structure

```
ai-cert-diagnostician-agent/
├── backend/
│   ├── main.py              # FastAPI app + /api/quiz endpoint
│   ├── data_loader.py       # PDF → Qdrant loader
│   ├── retriever.py         # Context retrieval
│   ├── state.py             # LangGraph state
│   ├── nodes.py             # Retriever + Evaluator nodes
│   ├── graph.py             # LangGraph workflow
│   ├── tests/               # Unit tests
│   ├── .env                 # Environment variables
│   └── requirements.txt     # Python dependencies
├── frontend/
│   ├── pages/
│   │   └── index.tsx        # Quiz interface
│   └── package.json         # Node dependencies
├── data/                    # Grade 3 Science PDFs (10 booklets)
└── docs/
    └── DEVIN_PHASE_PLAN.md  # Implementation plan
```

## 🔧 Technology Stack

### Backend
- FastAPI 0.111.0
- LangGraph 0.1.19
- LangChain 0.2.11
- Qdrant Client 1.9.2
- OpenAI 1.14.0

### Frontend
- Next.js 14.2.5
- React 18.3.1
- TypeScript 5.5.4

## 📈 Next Steps (Phase 2)

- Agentic reasoning extension
- RAGAS evaluation metrics
- Advanced diagnostic features
- Enhanced UI/UX

## 🎯 Exit Criteria Met

✅ All questions answered and scored  
✅ Personalized feedback generated  
✅ Average score calculated  
✅ Context retrieved from Qdrant  
✅ Full RAG + LangGraph pipeline functional

---

Built for AI Makerspace Certification Challenge - Phase 1
