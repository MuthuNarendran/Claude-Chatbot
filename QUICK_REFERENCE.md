# Quick Reference Guide

Fast lookup for common tasks and commands.

## Installation (One-Time Setup)

```bash
# Backend Setup
cd backend
python3 -m venv venv
source venv/bin/activate              # macOS/Linux
# OR: venv\Scripts\activate            # Windows
pip install -r requirements.txt
cp .env.example .env
# Edit .env and add: OPENAI_API_KEY=sk-...

# Frontend Setup
cd ../frontend
npm install
```

## Running the App

### Option 1: Two Terminals (Recommended)

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate              # macOS/Linux
# OR: venv\Scripts\activate            # Windows
python3 app.py
# Access: http://localhost:5000
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm start
# Opens: http://localhost:3000
```

### Option 2: Using Docker Compose

```bash
docker-compose up --build
# Backend: http://localhost:5000
# Frontend: http://localhost:3000
```

### Option 3: Production with Gunicorn

**Backend:**
```bash
cd backend
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## Common Commands

### Backend

```bash
# Activate virtual environment
source venv/bin/activate              # macOS/Linux
venv\Scripts\activate                 # Windows

# Install dependencies
pip install -r requirements.txt

# Run with Flask development server
python3 app.py

# Run with Gunicorn (production)
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# Test health endpoint
curl http://localhost:5000/api/health
```

### Frontend

```bash
# Install dependencies
npm install

# Start development server
npm start

# Build for production
npm run build

# Run production build
serve -s build -l 3000
```

### Kill Running Processes

**macOS/Linux:**
```bash
# Kill specific process
kill <PID>

# Kill by name
pkill -f "python3 app.py"
pkill -f "react-scripts"

# Find process on port
lsof -i :3000                         # Frontend
lsof -i :5000                         # Backend
```

**Windows:**
```bash
# Find process on port
netstat -ano | findstr :3000
netstat -ano | findstr :5000

# Kill process by PID
taskkill /PID <PID> /F
```

## API Quick Reference

### Generate Token
```bash
curl -X POST http://localhost:5000/api/token \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser"}'
```

**Response:**
```json
{
  "token": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### Send Message
```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <TOKEN>" \
  -d '{"messages":[{"role":"user","content":"Hello"}]}'
```

**Response:**
```json
{
  "content": "Hello! How can I help you?",
  "usage": {
    "input_tokens": 10,
    "output_tokens": 15
  }
}
```

### Health Check
```bash
curl http://localhost:5000/api/health
```

**Response:**
```json
{
  "status": "ok"
}
```

## File Locations

```
Claude-Chatbot/
├── backend/
│   ├── .env                    ← YOUR API KEY HERE
│   ├── app.py                  ← Main backend code
│   └── requirements.txt
├── frontend/
│   ├── src/App.js              ← Main React component
│   ├── src/App.css             ← Styling
│   └── package.json
└── Documentation Files
    ├── README.md               ← Full docs
    ├── QUICKSTART.md           ← 5-min setup
    ├── DEPLOYMENT_LOCAL.md     ← Detailed setup
    ├── SETUP_CHECKLIST.md      ← Verification
    └── ARCHITECTURE.md         ← System design
```

## Environment Variables

```bash
# Backend (.env file)
OPENAI_API_KEY=sk-your-key-here
SECRET_KEY=your-secret-key-change-in-production

# Frontend (.env file - optional)
REACT_APP_API_URL=http://localhost:5000/api
```

## Port Reference

| Service | Port | URL |
|---------|------|-----|
| Backend | 5000 | http://localhost:5000 |
| Frontend | 3000 | http://localhost:3000 |
| Production Backend | 80/443 | https://your-domain.com |

## Browser Console Errors

### CORS Error
- **Cause**: Backend not running
- **Fix**: Start backend on port 5000

### Token Invalid
- **Cause**: Token expired or invalid
- **Fix**: Generate new token (logout and login)

### API Error 500
- **Cause**: OpenAI API issue
- **Fix**: Check API key, check OpenAI status

## Performance Tips

```bash
# Clear npm cache
npm cache clean --force

# Rebuild frontend
npm run build

# Monitor resource usage
# macOS/Linux
top

# Windows
tasklist
```

## Debugging

### View Logs
```bash
# Backend logs (while running)
# Appears in terminal output

# Frontend logs
# Press F12 in browser → Console tab

# Check specific endpoint
curl -v http://localhost:5000/api/health
```

### Enable Verbose Output
```bash
# Flask debug logs
export FLASK_DEBUG=1
python3 app.py

# React debug logs
# Check browser console (F12)
```

## Keyboard Shortcuts

### Terminal
```
Ctrl+C   - Stop server
Ctrl+L   - Clear screen
Ctrl+Z   - Suspend (resume with 'fg')
```

### Browser
```
F12      - Open Developer Tools
Ctrl+Shift+Delete - Clear Cache
Ctrl+R   - Refresh page
Ctrl+Shift+R - Hard refresh (clear cache)
```

## Common Issues & Quick Fixes

| Issue | Fix |
|-------|-----|
| Port already in use | Kill process on port: `lsof -i :5000` → `kill <PID>` |
| Module not found | `pip install -r requirements.txt` |
| npm install fails | `npm cache clean --force && npm install` |
| No response from API | Check backend is running: `curl localhost:5000/api/health` |
| CORS error | Ensure backend is on port 5000, frontend on 3000 |
| Token invalid | Generate new token via frontend login |

## Git Commands

```bash
# View changes
git status
git diff

# Commit changes
git add .
git commit -m "Your message"

# View history
git log --oneline

# Reset to previous commit
git reset --hard HEAD~1
```

## Docker Commands

```bash
# Build and run
docker-compose up --build

# Stop services
docker-compose down

# View logs
docker-compose logs -f

# Rebuild after code changes
docker-compose up --build
```

## Security Checklist

- [ ] Change SECRET_KEY before production
- [ ] Never commit .env file
- [ ] Keep OPENAI_API_KEY confidential
- [ ] Use HTTPS in production
- [ ] Add rate limiting
- [ ] Validate user input
- [ ] Enable CORS properly

## Links

- [OpenAI API Docs](https://platform.openai.com/docs)
- [Flask Documentation](https://flask.palletsprojects.com)
- [React Documentation](https://react.dev)
- [OpenAI Status Page](https://status.openai.com)
- [npm Documentation](https://docs.npmjs.com)

## File Sizes & Installation Time

| Item | Size | Time |
|------|------|------|
| Python dependencies | ~200MB | 2-5 min |
| Node dependencies | ~400MB | 3-8 min |
| Backend startup | - | 5-10 sec |
| Frontend startup | - | 10-20 sec |
| First API call | - | 2-3 sec |

## Getting Help

1. **Check DEPLOYMENT_LOCAL.md** - Detailed setup guide
2. **Check SETUP_CHECKLIST.md** - Verify configuration
3. **Check README.md** - Full documentation
4. **Review ARCHITECTURE.md** - System design
5. **Check browser console** - Frontend errors (F12)
6. **Check terminal output** - Backend errors

---

**Bookmark this page for quick reference!** 🚀
