# 🚀 Start Application Locally

## Step-by-Step Guide

### Terminal 1: Start Qdrant (if not running)

```bash
docker run -d -p 6333:6333 --name qdrant qdrant/qdrant
```

### Terminal 2: Start Backend (FastAPI)

```bash
cd backend
source .venv/bin/activate
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend API: http://localhost:8000
API Docs: http://localhost:8000/docs

### Terminal 3: Start Frontend (Next.js)

```bash
cd frontend
npm run dev
```

Frontend: http://localhost:3000

## ✅ Quick Test

1. Open browser to http://localhost:3000
2. Answer all 5 quiz questions
3. Click "Submit Quiz"
4. View your score and personalized feedback!

## 🎯 What to Expect

- Questions load immediately
- After submit (5-10 seconds):
  - AI retrieves context from Qdrant
  - LangGraph evaluates each answer
  - GPT-4o-mini generates personalized feedback
  - Overall score displayed

## 🐛 Troubleshooting

**Backend won't start?**
- Check .env file has OPENAI_API_KEY
- Verify Qdrant is running: `docker ps`

**Frontend can't connect?**
- Ensure backend is running on port 8000
- Check browser console for errors

**No PDFs loaded?**
```bash
cd backend
source .venv/bin/activate
python data_loader.py
```
