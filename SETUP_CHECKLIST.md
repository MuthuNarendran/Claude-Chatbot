# Setup Checklist

Use this checklist to ensure everything is properly configured before running the chatbot.

## Pre-Setup

- [ ] Python 3.8+ installed
- [ ] Node.js 14+ and npm installed
- [ ] OpenAI API Key obtained from [platform.openai.com](https://platform.openai.com/api-keys)
- [ ] Project downloaded or cloned
- [ ] Terminal/Command Prompt open

## Backend Setup

- [ ] `cd backend` - Navigate to backend directory
- [ ] `python3 -m venv venv` - Create virtual environment
- [ ] `source venv/bin/activate` - Activate virtual environment (macOS/Linux)
  - OR `venv\Scripts\activate` (Windows)
- [ ] `pip install -r requirements.txt` - Install dependencies
- [ ] `cp .env.example .env` - Create .env file
- [ ] **Edit .env** - Add OPENAI_API_KEY
  ```
  OPENAI_API_KEY=sk-your-actual-key-here
  SECRET_KEY=dev-secret-key-change-in-production
  ```
- [ ] `python3 -c "from openai import OpenAI; print('✓ OK')"` - Verify OpenAI SDK

## Frontend Setup

- [ ] `cd ../frontend` - Navigate to frontend directory
- [ ] `npm install` - Install dependencies (takes 2-5 minutes)
- [ ] Wait for "added X packages" message
- [ ] No critical errors in output

## Starting the Application

**Terminal 1 - Backend:**
- [ ] Still in `backend` directory
- [ ] Virtual environment activated
- [ ] `python3 app.py`
- [ ] See "Running on http://127.0.0.1:5000"
- [ ] No errors in output

**Terminal 2 - Frontend:**
- [ ] Navigate to `frontend` directory
- [ ] `npm start`
- [ ] See "Compiled successfully!"
- [ ] Browser opens to http://localhost:3000 (or open manually)

## Testing

- [ ] Backend responds: `curl http://localhost:5000/api/health`
- [ ] Frontend loads: http://localhost:3000
- [ ] Page shows "Claude Chatbot" title
- [ ] Login form is visible

## First Chat

- [ ] Enter username (or leave blank)
- [ ] Click "Generate Token & Start Chat"
- [ ] See "Welcome to Claude Chatbot" message
- [ ] Type a test message: "Hello"
- [ ] Click Send button
- [ ] See loading animation
- [ ] Receive response from GPT-3.5 Turbo
- [ ] Response displays in chat window

## Success Indicators

✅ All of these should be true:
- Backend running on port 5000
- Frontend running on port 3000
- No error messages in terminals
- Token successfully generated
- Chat messages send and receive responses
- No CORS or authentication errors

## If Something Fails

1. **Check the logs** - Look at terminal output for error messages
2. **Verify prerequisites** - Make sure all tools are installed
3. **Check configuration** - Ensure .env file has correct API key
4. **Restart services** - Stop and start both backend and frontend
5. **Clear cache** - Browser cache, npm cache
6. **Read documentation** - See DEPLOYMENT_LOCAL.md for troubleshooting

## Optional: Advanced Testing

- [ ] Test with different messages
- [ ] Check token expiration (wait 24 hours or modify code)
- [ ] Test logout functionality
- [ ] Check responsive design on mobile (browser dev tools)
- [ ] Monitor browser console for JavaScript errors
- [ ] Check backend logs for API errors

## Security Reminders

⚠️ Before production deployment:
- [ ] Change SECRET_KEY to a strong value
- [ ] Never commit .env file to git
- [ ] Keep OPENAI_API_KEY confidential
- [ ] Implement rate limiting
- [ ] Enable HTTPS
- [ ] Add input validation

## Performance Notes

- First response may take 2-3 seconds (API call)
- Subsequent responses should be faster
- Conversation context is maintained in memory
- Refreshing page will clear message history

## Next Steps

After successful setup:
1. Read [README.md](README.md) for full documentation
2. Review [ARCHITECTURE.md](ARCHITECTURE.md) for system design
3. Customize styling in `frontend/src/App.css`
4. Add features to `backend/app.py`
5. Plan production deployment strategy

---

**Need help?** Check the troubleshooting section in [DEPLOYMENT_LOCAL.md](DEPLOYMENT_LOCAL.md)
