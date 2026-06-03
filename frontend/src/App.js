import React, { useState, useEffect, useRef } from 'react';
import axios from 'axios';
import './App.css';

const API_BASE_URL = 'http://localhost:5000/api';

function App() {
// frontend/src/App.js
const [messages, setMessages] = useState([
  {
    role: 'system',
    content: 'You are Claude, an AI assistant made by Anthropic. You are helpful, harmless, and honest. Answer everything that you know. If you do not know the answer, say you do not know.'
  }
]);
  const [input, setInput] = useState('');
  const [token, setToken] = useState(localStorage.getItem('authToken'));
  const [loading, setLoading] = useState(false);
  const [username, setUsername] = useState('');
  const [showAuth, setShowAuth] = useState(!token);
  const messagesEndRef = useRef(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  const generateToken = async (e) => {
    e.preventDefault();
    try {
      const response = await axios.post(`${API_BASE_URL}/token`, {
        username: username || 'user'
      });
      const newToken = response.data.token;
      setToken(newToken);
      localStorage.setItem('authToken', newToken);
      setShowAuth(false);
      setUsername('');
      setMessages([]);
    } catch (error) {
      console.error('Error generating token:', error);
      alert('Failed to generate token');
    }
  };

  const sendMessage = async (e) => {
    e.preventDefault();
    if (!input.trim()) return;

    const userMessage = { role: 'user', content: input };
    const updatedMessages = [...messages, userMessage];
    setMessages(updatedMessages);
    setInput('');
    setLoading(true);

    try {
      // Create empty assistant message that will be updated with streaming content
      const assistantMessage = {
        role: 'assistant',
        content: ''
      };
      setMessages([...updatedMessages, assistantMessage]);

      // Use fetch for streaming
      const response = await fetch(`${API_BASE_URL}/chat/stream`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({ messages: updatedMessages })
      });

      if (!response.ok) {
        if (response.status === 401) {
          alert('Token expired. Please generate a new token.');
          setToken(null);
          localStorage.removeItem('authToken');
          setShowAuth(true);
        } else {
          const errorData = await response.json();
          alert('Error: ' + (errorData.error || 'Failed to send message'));
        }
        setMessages(updatedMessages.slice(0, -1));
        setLoading(false);
        return;
      }

      // Handle streaming response
      const reader = response.body.getReader();
      const decoder = new TextDecoder();
      let fullContent = '';

      console.log('Starting to read stream...');

      while (true) {
        const { done, value } = await reader.read();
        if (done) {
          console.log('Stream complete');
          break;
        }

        const chunk = decoder.decode(value, { stream: true });
        console.log('Received chunk:', chunk);
        const lines = chunk.split('\n');

        for (const line of lines) {
          if (line.startsWith('data: ')) {
            try {
              const data = JSON.parse(line.slice(6));
              console.log('Parsed data:', data);

              if (data.done) {
                // Streaming complete
                console.log('Done flag received');
                break;
              } else if (data.token) {
                fullContent += data.token;
                console.log('Token received, full content:', fullContent);
                // Update the last message with accumulated content
                setMessages(prevMessages => {
                  const newMessages = [...prevMessages];
                  newMessages[newMessages.length - 1].content = fullContent;
                  return newMessages;
                });
              }
            } catch (e) {
              console.error('Error parsing stream data:', e, 'Line:', line);
            }
          }
        }
      }
    } catch (error) {
      console.error('Error sending message:', error);
      alert('Error: ' + (error.message || 'Failed to send message'));
      setMessages(updatedMessages.slice(0, -1));
    } finally {
      setLoading(false);
    }
  };

  const logout = () => {
    setToken(null);
    localStorage.removeItem('authToken');
    setShowAuth(true);
    setMessages([]);
  };

  if (showAuth) {
    return (
      <div className="auth-container">
        <div className="auth-box">
          <h1>Claude Chatbot</h1>
          <form onSubmit={generateToken}>
            <input
              type="text"
              placeholder="Enter your username (optional)"
              value={username}
              onChange={(e) => setUsername(e.target.value)}
            />
            <button type="submit">Generate Token & Start Chat</button>
          </form>
        </div>
      </div>
    );
  }

  return (
    <div className="chatbot-container">
      <div className="chat-header">
        <h1>Claude Chatbot</h1>
        <button className="logout-btn" onClick={logout}>Logout</button>
      </div>
      <div className="chat-messages">
        {messages.length === 0 && (
          <div className="welcome-message">
            <h2>Welcome to Claude Chatbot</h2>
            <p>Start a conversation with Claude Haiku by typing your message below.</p>
          </div>
        )}
        {messages
          .filter(message => message.role !== 'system')
          .map((message, index) => (
            <div
              key={index}
              className={`message ${message.role}`}
            >
              <div className="message-content">
                {message.content}
              </div>
            </div>
          ))}
        {loading && (
          <div className="message assistant">
            <div className="message-content loading">
              <span></span><span></span><span></span>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>
      <form className="chat-input-form" onSubmit={sendMessage}>
        <input
          type="text"
          placeholder="Type your message..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
          disabled={loading}
        />
        <button type="submit" disabled={loading || !input.trim()}>
          Send
        </button>
      </form>
    </div>
  );
}

export default App;
