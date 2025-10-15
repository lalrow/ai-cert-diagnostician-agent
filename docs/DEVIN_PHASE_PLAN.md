# 🧭 AI Makerspace Certification Challenge
## Devin Implementation Plan – Foundational Skill Diagnostician Agent

### 📘 Project Context

**Goal**: Build a local-first AI application that acts as a Foundational Skill Diagnostician Agent — a 5-question multiple-choice quiz system using LangGraph + FastAPI + Qdrant + Next.js + RAGAS.

The app should:
- Load the Grade 3 Science PDF already included in the repo
- Present a set of 5 multiple-choice questions per quiz session
- Accept user selections for each question
- Use a LangGraph Agent to:
  - Retrieve curriculum context (RAG)
  - Evaluate correctness for each answer
  - Return per-question and aggregate scores (0–1 range)
- Show short feedback and context excerpt per question

### ⚙️ PHASE 1 — Minimal Working Product

**Deadline**: Saturday morning  
**Goal**: 5-question multiple-choice quiz evaluated locally (no login)

#### MODULE 1 — Environment & Scaffold
- Setup FastAPI backend and Next.js frontend
- Configure env vars and start Qdrant (Docker)
- Verify /health returns 200
- ✅ Exit: pytest tests/test_health.py passes

#### MODULE 2 — PDF Loader & Qdrant Embedding
- Implement data_loader.py → load_pdf_to_qdrant()
- Split text (600/100) and embed via text-embedding-3-small
- Store metadata: {booklet, section, page}
- ✅ Exit: retrieval returns correct context (> 0.7 similarity)
- 🧪 pytest tests/test_retriever.py

#### MODULE 3 — LangGraph RAG Agent System
- state.py → question_set, user_answers, scores, feedbacks
- nodes.py → Retriever Node + Evaluator Node (LLM comparison)
- graph.py → evaluate_mcq_set(question_set, answers) returns list of {question, selected, score, feedback}
- ✅ Exit: correct answers ≥ 0.8 score
- 🧪 pytest tests/test_graph_eval.py

#### MODULE 4 — FastAPI API Layer
- Endpoint /api/quiz POST
  - Input: {questions:[...], answers:[...]}
  - Output: {results:[{q, selected, score, feedback}], avg_score}
- Add CORS middleware
- ✅ Exit: Valid JSON with scores and avg
- 🧪 pytest tests/test_api_quiz.py

#### MODULE 5 — Next.js Frontend (5-Question MCQ Quiz)
- Page /quiz.tsx:
  - Display 5 questions (random from set)
  - Each question has 4 choices (A–D)
  - User submits answers → POST to /api/quiz
  - Show per-question score and overall % in ResultsSummary.tsx
- ✅ Exit: UI renders 5 MCQs, submits, and shows scores
- 🧪 jest frontend/tests/quizPage.test.tsx

#### ✅ PHASE 1 EXIT TEST
- Start Qdrant + backend + frontend
- Complete one 5-question quiz
- Confirm scores + feedback render correctly
- All tests pass

### 🧩 Version Alignment (Required)

All packages must match Sessions 7–10:

| Component | Version |
|-----------|---------|
| python | 3.10 – 3.11 |
| langgraph | 0.1.x |
| langchain-openai | 0.1.x |
| ragas | 0.2.10 |
| qdrant-client | 1.9.x |
| fastapi | 0.111.x |
| uvicorn | 0.30.x |
| openai | 1.40.x |
| next | 14.x |
| react | 18.x |

### 📁 Implementation Status

- [x] Repository created
- [x] Data folder copied (Grade 3 Science PDFs)
- [ ] MODULE 1: Environment & Scaffold
- [ ] MODULE 2: PDF Loader & Qdrant
- [ ] MODULE 3: LangGraph Agent
- [ ] MODULE 4: FastAPI Layer
- [ ] MODULE 5: Next.js Frontend
- [ ] PHASE 1 EXIT TEST
