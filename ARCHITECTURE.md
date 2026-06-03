# Architecture Overview

## System Design

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend (React)                         │
│  • Chat UI Component                                         │
│  • Message Display & Input                                   │
│  • Token Management (localStorage)                           │
│  • Axios HTTP Client                                         │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       │ HTTP/HTTPS
                       │ (JSON)
                       ▼
┌─────────────────────────────────────────────────────────────┐
│              Backend (Flask + Python)                        │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐   │
│  │           API Routes                               │   │
│  │  • POST /api/token - Generate JWT Token            │   │
│  │  • POST /api/chat - Send message to Claude         │   │
│  │  • GET /api/health - Health check                  │   │
│  └─────────────────────────────────────────────────────┘   │
│                       │                                      │
│  ┌────────────────────┴────────────────────────────────┐   │
│  │         Middleware & Authentication                │   │
│  │  • JWT Token Validation                            │   │
│  │  • CORS Handler                                    │   │
│  │  • Request/Response Processing                     │   │
│  └────────────────────┬────────────────────────────────┘   │
│                       │                                      │
│  ┌────────────────────┴────────────────────────────────┐   │
│  │      OpenAI Integration Layer                      │   │
│  │  • OpenAI SDK Client                               │   │
│  │  • Message Formatting                              │   │
│  │  • Token Usage Tracking                            │   │
│  └─────────────────────────────────────────────────────┘   │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       │ HTTPS
                       │ (JSON)
                       ▼
┌─────────────────────────────────────────────────────────────┐
│              OpenAI GPT API                                  │
│  • Model: gpt-3.5-turbo                                     │
│  • Max Tokens: 1024                                         │
│  • Real-time Message Processing                             │
└─────────────────────────────────────────────────────────────┘
```

## Communication Flow

### 1. Authentication Flow

```
User Input (username)
    │
    ▼
Frontend: POST /api/token
    │
    ├─ Payload: { "username": "user" }
    │
    ▼
Backend: Generate JWT Token
    │
    ├─ payload: { username, iat, exp }
    ├─ signed with SECRET_KEY
    ├─ expires in 24 hours
    │
    ▼
Response: { "token": "eyJ0eXAi..." }
    │
    ▼
Frontend: Store in localStorage
```

### 2. Chat Message Flow

```
User Types Message
    │
    ▼
Frontend: POST /api/chat
    │
    ├─ Headers: { Authorization: "Bearer {token}" }
    ├─ Body: { messages: [...conversation history...] }
    │
    ▼
Backend: Validate JWT Token
    │
    ├─ Extract token from header
    ├─ Verify signature with SECRET_KEY
    ├─ Check expiration
    │
    ▼
Backend: Send to Claude API
    │
    ├─ Model: claude-3-5-haiku
    ├─ Messages: [...conversation...]
    │
    ▼
Claude API: Process & Generate Response
    │
    ▼
Backend: Extract Response
    │
    ├─ Content from response
    ├─ Token usage metrics
    │
    ▼
Response: { "content": "...", "usage": {...} }
    │
    ▼
Frontend: Display Message
    │
    ▼
Update Conversation History
```

## Data Models

### JWT Token Structure

```json
{
  "username": "user",
  "iat": 1609459200,
  "exp": 1609545600,
  "header": {
    "alg": "HS256",
    "typ": "JWT"
  }
}
```

### Message Object

```json
{
  "role": "user",
  "content": "Hello, how are you?"
}
```

### API Response

```json
{
  "content": "I'm doing well, thank you for asking!",
  "usage": {
    "input_tokens": 15,
    "output_tokens": 12
  }
}
```

## Technology Stack

### Frontend
- **React 18**: UI framework
- **Axios**: HTTP client
- **CSS3**: Styling with gradients and animations
- **localStorage**: Client-side token storage

### Backend
- **Flask 3.0**: Web framework
- **Flask-CORS**: Cross-origin resource sharing
- **PyJWT**: JWT token generation and validation
- **OpenAI SDK**: GPT API integration
- **Gunicorn**: WSGI application server

### External Services
- **OpenAI GPT API**: AI model endpoint

## Security Considerations

### Token Security
- ✅ Tokens signed with SECRET_KEY
- ✅ 24-hour expiration time
- ✅ Verified on every request
- ✅ Stored in localStorage (XSS exposure noted)

### API Security
- ✅ CORS enabled (restrict in production)
- ✅ Environment variables for secrets
- ✅ HTTPS required in production
- ⚠️ Rate limiting needed
- ⚠️ Input validation recommended

### Production Checklist
- [ ] Change SECRET_KEY
- [ ] Use strong SECRET_KEY
- [ ] Enable HTTPS
- [ ] Restrict CORS origins
- [ ] Add rate limiting
- [ ] Add request validation
- [ ] Use environment-specific configs
- [ ] Monitor token usage
- [ ] Add audit logging

## Deployment Options

### Option 1: Docker Compose (Recommended)
```bash
docker-compose up --build
```
- Single command deployment
- Both services start together
- Network isolation
- Easy to scale

### Option 2: Manual Setup
```bash
# Terminal 1
cd backend && python app.py

# Terminal 2
cd frontend && npm start
```

### Option 3: Cloud Deployment
- Backend: Heroku, AWS EC2, Google Cloud Run
- Frontend: Vercel, Netlify, AWS S3 + CloudFront
- Database: Not needed (stateless)

## Scalability

### Current Limitations
- In-memory state only
- Single backend process
- No message persistence
- No user management

### For Production
1. Add message database (PostgreSQL/MongoDB)
2. Implement user authentication (OAuth/Auth0)
3. Add Redis for caching
4. Use load balancer
5. Implement message queuing
6. Add monitoring/logging
7. Rate limiting per user
8. Message pagination

## Performance Metrics

### Expected Response Times
- Token generation: < 100ms
- Message sending: < 1-3s (includes API call)
- Token validation: < 10ms
- UI update: < 100ms

### API Rate Limits
- Claude API: Check Anthropic documentation
- No rate limiting in current implementation
- Recommend: 10 requests/min per user in production

## Error Handling

### Frontend
- ✅ Token expiration handling
- ✅ Network error display
- ✅ API error messages
- ✅ Input validation

### Backend
- ✅ Token validation errors
- ✅ API endpoint errors
- ✅ Exception handling
- ⚠️ Detailed error logging recommended

## Monitoring & Logging

### Current Logging
- Flask console output
- Browser console (frontend)
- Network tab (API calls)

### Recommended for Production
- Structured logging (JSON format)
- Centralized logging (ELK stack)
- Application performance monitoring
- Error tracking (Sentry)
- Usage metrics/analytics
