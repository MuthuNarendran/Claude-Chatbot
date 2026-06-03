# Local Deployment Guide

Complete step-by-step guide to deploy the OpenAI Chatbot on your local machine.

## Prerequisites

Before you start, make sure you have:
- **Python 3.8+** installed
- **Node.js 14+** and **npm** installed
- **OpenAI API Key** (get from [platform.openai.com](https://platform.openai.com/api-keys))
- **Git** (optional, for version control)

### Verify Installations

```bash
# Check Python
python3 --version

# Check Node.js
node --version

# Check npm
npm --version
```

## Step 1: Clone or Download the Project

### Option A: Using Git
```bash
git clone <repository-url> Claude-Chatbot
cd Claude-Chatbot
```

### Option B: Download Manually
1. Download the project files
2. Extract to your desired location
3. Navigate to the project directory

```bash
cd Claude-Chatbot
```

## Step 2: Set Up the Backend

### 2.1 Navigate to Backend Directory
```bash
cd backend
```

### 2.2 Create Virtual Environment (Recommended)

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### 2.3 Install Python Dependencies
```bash
pip install -r requirements.txt
```

Expected output:
```
Successfully installed Flask-3.0.0 openai-1.x.x PyJWT-2.x.x ...
```

### 2.4 Configure Environment Variables

```bash
# Copy the example file
cp .env.example .env

# Edit the .env file with your editor
# On macOS/Linux
nano .env

# On Windows (use Notepad or VS Code)
# Open .env file and edit it
```

**Update the .env file:**
```
OPENAI_API_KEY=sk-your-actual-openai-api-key-here
SECRET_KEY=your-secret-key-change-this-in-production
```

### 2.5 Verify Backend Setup
```bash
# Test if dependencies are correctly installed
python3 -c "from openai import OpenAI; print('✓ OpenAI SDK is installed')"
```

## Step 3: Set Up the Frontend

### 3.1 Navigate to Frontend Directory
```bash
cd ../frontend
# or if you're in backend, go up one level
cd ..
cd frontend
```

### 3.2 Install Node Dependencies
```bash
npm install --cache=/tmp/npm-cache
```

This might take 2-5 minutes. Watch for:
- ✅ "added X packages"
- ⚠️ Deprecation warnings are normal
- ❌ If errors occur, check npm version or try `npm install --legacy-peer-deps`

## Step 4: Start the Servers

You'll need **two terminal windows/tabs** for this.

### Terminal 1: Start Backend Server

```bash
cd backend

# Make sure virtual environment is activated
# macOS/Linux: source venv/bin/activate
# Windows: venv\Scripts\activate

python3 app.py
```

**Expected output:**
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
 * Restarting with stat
 * Debugger is active!
```

✅ **Backend is now running on `http://localhost:5000`**

### Terminal 2: Start Frontend Server

```bash
cd frontend

npm start
```

**Expected output:**
```
> claude-chatbot-frontend@1.0.0 start
> react-scripts start

Compiled successfully!

You can now view claude-chatbot-frontend in the browser.

  Local:            http://localhost:3000
  On Your Network:  http://192.168.1.2:3000
```

✅ **Frontend is now running on `http://localhost:3000`**

## Step 5: Access Your Chatbot

### Open Your Browser
Navigate to: **http://localhost:3000**

### Using the Chatbot
1. **Enter username** (optional) and click "Generate Token & Start Chat"
2. **Type your message** in the input field
3. **Click Send** or press Enter
4. **Wait for Claude's response** (should appear in 1-3 seconds)
5. **Continue chatting** - context is maintained automatically
6. **Logout** when done to end the session

## Directory Structure

```
Claude-Chatbot/
├── backend/
│   ├── venv/                    # Virtual environment (created after setup)
│   ├── app.py                   # Main Flask application
│   ├── requirements.txt         # Python dependencies
│   ├── .env                     # Environment variables (YOUR API KEY HERE)
│   └── .env.example             # Template for .env
│
├── frontend/
│   ├── node_modules/            # npm packages (created after npm install)
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── App.js
│   │   ├── App.css
│   │   ├── index.js
│   │   └── index.css
│   ├── package.json
│   └── package-lock.json
│
├── README.md                    # Full documentation
├── QUICKSTART.md               # Quick start guide
└── ARCHITECTURE.md             # System design
```

## Troubleshooting

### Backend Issues

**"Port 5000 already in use"**
```bash
# Kill the process using port 5000
# macOS/Linux:
lsof -i :5000
kill -9 <PID>

# Windows:
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

**"Module not found: openai"**
```bash
# Make sure virtual environment is activated
pip install openai>=1.3.0
```

**"OPENAI_API_KEY not found"**
```bash
# Verify .env file exists in backend directory
cat .env

# Make sure file contains:
# OPENAI_API_KEY=sk-...
# SECRET_KEY=...
```

### Frontend Issues

**"npm: command not found"**
- Node.js/npm not installed. Download from [nodejs.org](https://nodejs.org)
- Restart terminal after installation

**"Port 3000 already in use"**
```bash
# macOS/Linux:
lsof -i :3000
kill -9 <PID>

# Windows:
netstat -ano | findstr :3000
taskkill /PID <PID> /F
```

**"npm install fails"**
```bash
# Clear npm cache
npm cache clean --force

# Try installing again
npm install --legacy-peer-deps
```

### API Communication Issues

**"Failed to connect to backend"**
- Ensure backend is running on port 5000
- Check for CORS errors in browser console
- Verify both services are running

**"Token generation fails"**
- Backend may not be running
- Check backend logs for errors
- Verify SECRET_KEY is set in .env

**"No response from Claude"**
- Verify OPENAI_API_KEY is correct in .env
- Check your OpenAI account has active API access
- Check account has available API credits

## Development Tips

### Backend Development
```bash
# Running with auto-reload (already enabled)
python3 app.py

# Debug mode is enabled, so changes auto-reload
# If changes don't reflect, restart the server
```

### Frontend Development
```bash
# React hot-reload is enabled
# Changes to src/ files auto-refresh in browser
# No restart needed!
```

### Testing Endpoints with cURL

```bash
# Health check
curl http://localhost:5000/api/health

# Generate token
curl -X POST http://localhost:5000/api/token \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser"}'

# Send message (replace TOKEN with actual token)
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer TOKEN" \
  -d '{"messages":[{"role":"user","content":"Hello"}]}'
```

## Stopping the Servers

### From Terminal
- Press **Ctrl+C** in each terminal running a server

### From System

**macOS/Linux:**
```bash
pkill -f "python3 app.py"
pkill -f "react-scripts"
```

**Windows:**
```bash
taskkill /F /IM node.exe
```

## Production Deployment

For production deployment (not local development), see [README.md](README.md#production) for:
- Docker deployment
- Cloud hosting (Heroku, AWS, etc.)
- HTTPS configuration
- Rate limiting
- Database setup

## Performance Optimization

### For Local Development
The current setup is optimized for development with:
- ✅ Hot-reload enabled
- ✅ Debug mode active
- ✅ CORS enabled for all origins
- ⚠️ No rate limiting

### Common Issues & Solutions

| Issue | Cause | Solution |
|-------|-------|----------|
| Slow response | API delay | Check OpenAI status page |
| Memory leak | Long running process | Restart servers periodically |
| Stale data | Browser cache | Clear cache: Ctrl+Shift+Delete |
| CORS errors | Backend not running | Start backend first |

## Getting Help

1. **Check logs**: Look at terminal output for error messages
2. **Read documentation**: See README.md and ARCHITECTURE.md
3. **Test manually**: Use cURL to test API endpoints
4. **Check OpenAI status**: Visit [status.openai.com](https://status.openai.com)

## Next Steps After Setup

1. ✅ Test the chatbot with a few messages
2. 🔐 Change SECRET_KEY to a strong value
3. 📚 Review ARCHITECTURE.md to understand the system
4. 🚀 Consider deploying to production
5. 🎨 Customize styling in `frontend/src/App.css`
6. 🔧 Add features to `backend/app.py`

---

**Happy Chatting! 🚀**

If you encounter any issues, check the troubleshooting section or refer to the project documentation.
