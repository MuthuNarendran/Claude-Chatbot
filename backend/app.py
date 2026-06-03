import os
import jwt
import json
import time
from datetime import datetime, timedelta
from functools import wraps
from flask import Flask, request, jsonify
from flask_cors import CORS
from anthropic import Anthropic
from dotenv import load_dotenv, dotenv_values

# Import shared tool functions from tools.py
from tools import get_current_time, get_weather, search_employee_document, get_github_info, load_vector_db

# Load environment variables
import os.path
env_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(env_path)
config = dotenv_values(env_path)

app = Flask(__name__)
CORS(app)

SECRET_KEY = config.get('SECRET_KEY', os.getenv('SECRET_KEY', 'your-secret-key-change-this-in-production'))
ANTHROPIC_API_KEY = config.get('ANTHROPIC_API_KEY', os.getenv('ANTHROPIC_API_KEY'))
print(f"Loaded ANTHROPIC_API_KEY: {ANTHROPIC_API_KEY[:20] if ANTHROPIC_API_KEY else 'NOT LOADED'}...")

client = Anthropic(api_key=ANTHROPIC_API_KEY)

# Load vector DB on startup
load_vector_db()

# ─────────────────────────────────────────────
# Tool definitions for Claude API
# ─────────────────────────────────────────────
TOOLS = [
    {
        "name": "get_current_time",
        "description": "Get the current date and time in the format YYYY-MM-DD HH:MM:SS",
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    {
        "name": "get_weather",
        "description": "Get the current weather for a specific city",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "The city name (e.g., 'New York', 'London', 'Tokyo')"
                }
            },
            "required": ["city"]
        }
    },
    {
        "name": "get_github_info",
        "description": "Get GitHub account details or repositories for the authenticated user. Use when user asks about their GitHub profile, account info, or repositories.",
        "input_schema": {
            "type": "object",
            "properties": {
                "info_type": {
                    "type": "string",
                    "enum": ["account", "repos"],
                    "description": "'account' for profile details, 'repos' for repository list"
                }
            },
            "required": []
        }
    },
    {
        "name": "search_employee_document",
        "description": "Search the Muthu Mushrooms Employee Rules & Code of Conduct document for information about policies, rules, procedures, and guidelines. Use this for questions about employee conduct, food safety, health & safety, hygiene requirements, or workplace rules.",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Search query or keywords related to what you're looking for"
                }
            },
            "required": ["query"]
        }
    }
]

def execute_tool(tool_name, tool_input):
    """Route tool calls to shared tool functions in tools.py"""
    if tool_name == "get_current_time":
        return get_current_time()
    elif tool_name == "get_weather":
        return get_weather(tool_input.get("city", "Unknown"))
    elif tool_name == "get_github_info":
        return get_github_info(tool_input.get("info_type", "account"))
    elif tool_name == "search_employee_document":
        return search_employee_document(tool_input.get("query", ""))
    else:
        return f"Unknown tool: {tool_name}"

# ─────────────────────────────────────────────
# Auth
# ─────────────────────────────────────────────
def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'error': 'Token is missing'}), 401
        try:
            token = token.split(' ')[1]
            jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        except (IndexError, jwt.InvalidTokenError):
            return jsonify({'error': 'Invalid token'}), 401
        return f(*args, **kwargs)
    return decorated

# ─────────────────────────────────────────────
# Routes
# ─────────────────────────────────────────────
@app.route('/api/token', methods=['POST'])
def generate_token():
    data = request.json
    username = data.get('username', 'user')
    token = jwt.encode({
        'username': username,
        'iat': datetime.utcnow(),
        'exp': datetime.utcnow() + timedelta(hours=24)
    }, SECRET_KEY, algorithm='HS256')
    return jsonify({'token': token}), 200

@app.route('/api/chat/stream', methods=['POST'])
@token_required
def chat_stream():
    data = request.json
    messages = data.get('messages', [])

    if not messages:
        return jsonify({'error': 'No messages provided'}), 400

    # Extract system message
    system_message = None
    filtered_messages = []
    for message in messages:
        if message.get('role') == 'system':
            system_message = message.get('content')
        else:
            filtered_messages.append(message)

    if not system_message:
        system_message = 'You are Claude, an AI assistant made by Anthropic. You are helpful, harmless, and honest.'

    try:
        response = client.messages.create(
            model='claude-haiku-4-5-20251001',
            max_tokens=1024,
            system=system_message,
            messages=filtered_messages,
            tools=TOOLS
        )

        # Handle tool use loop
        while response.stop_reason == "tool_use":
            filtered_messages.append({"role": "assistant", "content": response.content})
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    result = execute_tool(block.name, block.input)
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result
                    })
            filtered_messages.append({"role": "user", "content": tool_results})
            response = client.messages.create(
                model='claude-haiku-4-5-20251001',
                max_tokens=1024,
                system=system_message,
                messages=filtered_messages,
                tools=TOOLS
            )

        # Stream final response word-by-word
        def generate():
            for block in response.content:
                if hasattr(block, 'text'):
                    words = block.text.split(' ')
                    for i, word in enumerate(words):
                        token = word + (' ' if i < len(words) - 1 else '')
                        yield f"data: {json.dumps({'token': token})}\n\n"
                        time.sleep(0.05)
            yield f"data: {json.dumps({'done': True, 'usage': {'input_tokens': response.usage.input_tokens, 'output_tokens': response.usage.output_tokens}})}\n\n"

        return app.response_class(generate(), mimetype='text/event-stream')

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'}), 200

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(debug=True, port=port)
