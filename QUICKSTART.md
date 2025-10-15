# ⚡ Quick Start Guide

## Step 1: Get the Code on Your Windows Machine

Since you're working with Devin, the code is currently on Devin's VM. Here's how to get it to your machine:

### Option A: Via GitHub (Recommended)

1. **Create the repository on GitHub:**
   - Go to https://github.com/new
   - Repository name: `ai-cert-diagnostician-agent`
   - Visibility: Public
   - **Do NOT** initialize with README
   - Click "Create repository"

2. **I'll push the code** (tell me when the repo is created)

3. **You clone it:**
   ```powershell
   cd C:\Lalit\workspace\AI\AIMakerspace
   git clone https://github.com/lalrow/ai-cert-diagnostician-agent.git
   cd ai-cert-diagnostician-agent
   ```

### Option B: Direct Copy from AIE8 Structure

If you already have the AIE8 repo locally, I can give you the files to copy over.

## Step 2: Quick Install (5 Minutes)

```powershell
# 1. Start Qdrant
docker run -d -p 6333:6333 --name qdrant qdrant/qdrant

# 2. Setup Backend
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

# Add your OpenAI API key to .env file
copy .env.example .env
notepad .env
# (Add your API key, save, close)

# Load PDFs (one-time, ~30 seconds)
python data_loader.py

# 3. Start Backend (keep this window open)
uvicorn main:app --reload
```

Open a NEW PowerShell window:

```powershell
# 4. Setup Frontend
cd frontend
npm install

# 5. Start Frontend (keep this window open)
npm run dev
```

## Step 3: Test It! 🎉

Open browser to: **http://localhost:3000**

Take the 5-question quiz and see AI-powered feedback!

## 📖 Full Instructions

See **WINDOWS_INSTALL.md** for detailed step-by-step guide with troubleshooting.

## ❓ Which Step Are You On?

Let me know:
- [ ] Need to create GitHub repo
- [ ] Have GitHub repo, ready to clone
- [ ] Already have the code, need install help
- [ ] Something else

I'll guide you through!
