# OpenAI Chatbot

A full-stack chatbot application that connects to OpenAI's GPT API. Features token-based authentication, a modern React frontend, and a Python Flask backend.

## Features

- 🤖 **OpenAI GPT Integration**: Powered by GPT-3.5 Turbo for intelligent responses
- 🔐 **Token-Based Authentication**: JWT tokens for secure API communication
- ⚛️ **Modern React Frontend**: Clean, responsive chat interface
- 🐍 **Python Backend**: Flask API with CORS support
- 💾 **Message History**: Maintains conversation context
- 📱 **Responsive Design**: Works on desktop and mobile devices

## Project Structure

```
claude-chatbot/
├── backend/
│   ├── app.py                 # Flask application
│   ├── requirements.txt       # Python dependencies
│   └── .env.example          # Environment variables template
├── frontend/
│   ├── src/
│   │   ├── App.js            # Main React component
│   │   ├── App.css           # Styling
│   │   ├── index.js          # React entry point
│   │   └── index.css         # Global styles
│   ├── public/
│   │   └── index.html        # HTML template
│   └── package.json          # JavaScript dependencies
├── .gitignore
└── README.md
```

## Prerequisites

- **Python** 3.8 or higher
- **Node.js** 14 or higher
- **npm** or **yarn**
- **OpenAI API Key** (get it from [platform.openai.com](https://platform.openai.com/api-keys))

## Setup Instructions

### 1. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=your-api-key-here
```

### 2. Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Create .env file (optional, for custom API endpoint)
echo "REACT_APP_API_URL=http://localhost:5000/api" > .env
```

## Running the Application

### Start Backend Server

```bash
cd backend
python app.py
```

The backend will start on `http://localhost:5000`

### Start Frontend Development Server

In a new terminal:

```bash
cd frontend
npm start
```

The frontend will open at `http://localhost:3000`

## How to Use

1. **Generate Token**: Enter a username (optional) and click "Generate Token & Start Chat"
2. **Chat**: Type your message and click Send or press Enter
3. **Logout**: Click the Logout button to end the session

## API Endpoints

### 1. Generate Token
- **Endpoint**: `POST /api/token`
- **Body**: 
  ```json
  {
    "username": "user"
  }
  ```
- **Response**:
  ```json
  {
    "token": "eyJ0eXAiOiJKV1QiLCJhbGc..."
  }
  ```

### 2. Send Message
- **Endpoint**: `POST /api/chat`
- **Headers**:
  ```
  Authorization: Bearer <token>
  ```
- **Body**:
  ```json
  {
    "messages": [
      {
        "role": "user",
        "content": "Hello!"
      }
    ]
  }
  ```
- **Response**:
  ```json
  {
    "content": "Hello! How can I help you today?",
    "usage": {
      "input_tokens": 10,
      "output_tokens": 12
    }
  }
  ```

### 3. Health Check
- **Endpoint**: `GET /api/health`
- **Response**: 
  ```json
  {
    "status": "ok"
  }
  ```

## Authentication

The application uses JWT (JSON Web Tokens) for authentication:

1. User submits username to generate a token
2. Token is stored in browser's localStorage
3. Token is sent with every API request in the `Authorization` header
4. Backend validates token before processing requests
5. Token expires after 24 hours

## Environment Variables

### Backend (.env)
```
OPENAI_API_KEY=your-openai-api-key
SECRET_KEY=your-secret-key-change-this-in-production
```

### Frontend (.env) - Optional
```
REACT_APP_API_URL=http://localhost:5000/api
```

## Technology Stack

- **Frontend**: React 18, Axios, CSS3
- **Backend**: Flask 3.0, Python 3.8+
- **Authentication**: JWT (PyJWT)
- **AI**: Anthropic Claude API
- **Styling**: Gradient-based modern UI

## Model Information

The chatbot uses **GPT-3.5 Turbo** (`gpt-3.5-turbo`):
- Fast response times
- Cost-effective
- Suitable for real-time conversations
- Max tokens set to 1024 per response

## Troubleshooting

### Token Generation Fails
- Ensure backend is running on port 5000
- Check CORS settings in backend

### API Errors
- Verify `OPENAI_API_KEY` is set correctly
- Check that both backend and frontend are running
- Look at browser console and backend logs for errors

### CORS Issues
- Backend has CORS enabled for all origins
- If issues persist, update CORS settings in `backend/app.py`

### Responses Are Empty
- Check your OpenAI API quota and billing status
- Verify API key has access to GPT models

## Development

### Adding New Features

1. **Backend**: Add new routes in `backend/app.py`
2. **Frontend**: Update `frontend/src/App.js` and components as needed
3. **Styling**: Modify `frontend/src/App.css` for UI changes

### Building for Production

```bash
# Frontend build
cd frontend
npm run build

# Backend deployment
# Set production environment variables
# Use a production WSGI server like Gunicorn
pip install gunicorn
gunicorn -w 4 app:app
```

## Security Notes

⚠️ **Important**: 
- Change the `SECRET_KEY` in production
- Never commit `.env` files with real API keys
- Use HTTPS in production
- Implement rate limiting for production use
- Consider adding request validation

## License

MIT License - feel free to use this project for your own purposes.

## Support

For issues with:
- **OpenAI API**: Check [OpenAI Documentation](https://platform.openai.com/docs)
- **React**: Visit [React Docs](https://react.dev)
- **Flask**: Check [Flask Documentation](https://flask.palletsprojects.com)
