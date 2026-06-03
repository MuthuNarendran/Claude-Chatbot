# Quick Start Guide

Get the Claude Chatbot running in 5 minutes!

## Prerequisites

- Python 3.8+
- Node.js 14+
- OpenAI API Key ([get it here](https://platform.openai.com/api-keys))

## Step 1: Get Your API Key

1. Go to [platform.openai.com](https://platform.openai.com/api-keys)
2. Sign up or log in with your OpenAI account
3. Navigate to API Keys section
4. Create and copy your API key

## Step 2: Setup Backend

```bash
# From project root
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Setup environment
cp .env.example .env
# Open .env and paste your OpenAI API key
nano .env  # or use your preferred editor
```

## Step 3: Setup Frontend

```bash
# From project root
cd frontend

# Install dependencies
npm install
```

## Step 4: Run the Application

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate  # Windows: venv\Scripts\activate
python app.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm start
```

The app will open at `http://localhost:3000` 🎉

## Step 5: Start Chatting!

1. Enter a username (or leave blank for "user")
2. Click "Generate Token & Start Chat"
3. Type your message and click Send

## Common Issues

**Backend won't start?**
- Make sure port 5000 is not in use: `lsof -i :5000`
- Check API key is in `.env`

**Frontend won't connect?**
- Ensure backend is running first
- Check browser console for errors
- Verify CORS is enabled

**No response from Claude?**
- Check API key is valid
- Verify API quota in Anthropic console
- Check backend logs for errors

## Next Steps

- Read [README.md](README.md) for detailed documentation
- Deploy to production (see README for guide)
- Customize styling in `frontend/src/App.css`
- Add features to `backend/app.py`
