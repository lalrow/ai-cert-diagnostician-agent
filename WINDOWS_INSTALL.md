# 🪟 Windows Installation Guide

Complete step-by-step instructions to run the Grade 3 Science Quiz on your Windows machine.

## 📋 Prerequisites

Before starting, install these on your Windows machine:

### 1. Python 3.10 or 3.11
Download from: https://www.python.org/downloads/
- ✅ During installation, check "Add Python to PATH"
- Verify: Open PowerShell and run `python --version`

### 2. Node.js 18 or higher
Download from: https://nodejs.org/
- Install the LTS version
- Verify: Open PowerShell and run `node --version`

### 3. Docker Desktop
Download from: https://www.docker.com/products/docker-desktop/
- Install and start Docker Desktop
- Verify: Open PowerShell and run `docker --version`

### 4. Git
Download from: https://git-scm.com/download/win
- Verify: Open PowerShell and run `git --version`

### 5. OpenAI API Key
- Get your API key from: https://platform.openai.com/api-keys
- Keep it handy - you'll need it later

## 🚀 Installation Steps

### Step 1: Clone the Repository

Open PowerShell and run:

```powershell
cd C:\Lalit\workspace\AI\AIMakerspace
git clone https://github.com/lalrow/ai-cert-diagnostician-agent.git
cd ai-cert-diagnostician-agent
```

### Step 2: Start Qdrant (Vector Database)

```powershell
docker run -d -p 6333:6333 --name qdrant qdrant/qdrant
```

Verify it's running:
```powershell
docker ps
```

You should see `qdrant` in the list.

### Step 3: Setup Backend

Open a NEW PowerShell window:

```powershell
cd C:\Lalit\workspace\AI\AIMakerspace\ai-cert-diagnostician-agent\backend

# Create virtual environment
python -m venv .venv

# Activate it
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Step 4: Configure OpenAI API Key

```powershell
# Still in the backend directory
copy .env.example .env
notepad .env
```

In Notepad, replace `your_openai_api_key_here` with your actual OpenAI API key, then save and close.

### Step 5: Load Science PDFs into Qdrant

```powershell
# Make sure .venv is still activated
python data_loader.py
```

This will:
- Load 10 Grade 3 Science PDF booklets
- Create 80 text chunks
- Generate embeddings
- Store in Qdrant

**Expected output**: "✅ PDF loading complete!" (takes ~30 seconds)

### Step 6: Start Backend Server

```powershell
# In the same PowerShell (backend directory, .venv activated)
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Keep this window open!** You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Step 7: Setup Frontend

Open a THIRD PowerShell window:

```powershell
cd C:\Lalit\workspace\AI\AIMakerspace\ai-cert-diagnostician-agent\frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

**Keep this window open too!** You should see:
```
▲ Next.js 14.2.5
- Local:        http://localhost:3000
✓ Ready in 1240ms
```

## 🎯 Test the Application

1. Open your web browser
2. Go to: **http://localhost:3000**
3. You should see the "Grade 3 Science Quiz" page
4. Answer all 5 questions
5. Click "Submit Quiz"
6. Wait 5-10 seconds for AI evaluation
7. View your score and personalized feedback!

## ✅ What You Should See

### Main Quiz Page
- 5 multiple-choice questions about science topics
- Topics: Photosynthesis, Earthquakes, Solar Eclipse, Saturn, Simple Machines
- Clean interface with radio buttons for each choice

### After Submitting
- Overall score (e.g., "Your Score: 80%")
- Per-question results:
  - ✓ Correct (green) or ✗ Incorrect (red)
  - Your answer vs correct answer
  - Personalized AI feedback
  - Context from the curriculum

## 🐛 Troubleshooting

### "Module not found" error in backend
```powershell
# Make sure .venv is activated (you should see (.venv) in prompt)
.venv\Scripts\activate
pip install -r requirements.txt
```

### Frontend won't start
```powershell
# Delete node_modules and reinstall
rm -r node_modules
npm install
npm run dev
```

### "Connection refused" when submitting quiz
- Make sure backend is running on port 8000
- Check PowerShell window running `uvicorn`
- Try: http://localhost:8000/health in your browser

### Qdrant not running
```powershell
docker start qdrant
# Or if it doesn't exist:
docker run -d -p 6333:6333 --name qdrant qdrant/qdrant
```

### PDFs not loaded
```powershell
cd backend
.venv\Scripts\activate
python data_loader.py
```

## 📊 Stopping the Application

When you're done testing:

1. **Frontend**: Press `Ctrl+C` in the frontend PowerShell
2. **Backend**: Press `Ctrl+C` in the backend PowerShell  
3. **Qdrant**: 
   ```powershell
   docker stop qdrant
   ```

## 🔄 Restarting Later

To run again later:

```powershell
# Terminal 1: Start Qdrant (if stopped)
docker start qdrant

# Terminal 2: Backend
cd C:\Lalit\workspace\AI\AIMakerspace\ai-cert-diagnostician-agent\backend
.venv\Scripts\activate
uvicorn main:app --reload

# Terminal 3: Frontend
cd C:\Lalit\workspace\AI\AIMakerspace\ai-cert-diagnostician-agent\frontend
npm run dev
```

Then open: http://localhost:3000

## 🎓 Sample Questions

The quiz includes these topics:
1. **Photosynthesis** - How plants make food
2. **Earthquakes** - What causes them
3. **Solar Eclipse** - What happens during one
4. **Saturn** - The ringed planet
5. **Simple Machines** - Tools that help us

## 💡 Tips

- Each quiz submission costs ~$0.01 in OpenAI API calls
- The AI feedback is generated by GPT-4o-mini
- Context is retrieved from real Grade 3 Science curriculum PDFs
- You can take the quiz multiple times - it uses the same 5 questions

## 🆘 Need Help?

If you encounter any issues:
1. Check all 3 PowerShell windows are still running
2. Verify Qdrant is running: `docker ps`
3. Test backend health: http://localhost:8000/health
4. Check browser console for errors (F12)

---

**Enjoy testing your Grade 3 Science knowledge!** 🧪🔬🌱
