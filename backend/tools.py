import os
import requests
import numpy as np
from datetime import datetime
from docx import Document
from sentence_transformers import SentenceTransformer
import faiss
from github_mcp import get_github_account_info, get_github_repos

# ─────────────────────────────────────────────
# Vector DB setup for RAG
# ─────────────────────────────────────────────
DOCUMENT_PATH = '/Users/muthunarendran/muthu-demo/Documents/muthu_mushrooms_employee_rules.docx'
embedding_model = None
vector_db = None
document_chunks = None

def create_chunks(text, chunk_size=300, overlap=50):
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size - overlap):
        chunk = ' '.join(words[i:i + chunk_size])
        if chunk.strip():
            chunks.append(chunk)
    return chunks

def load_vector_db():
    global embedding_model, vector_db, document_chunks
    try:
        print("📚 Loading embedding model (all-MiniLM-L6-v2)...")
        embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        print("✓ Embedding model loaded")

        print("📄 Loading document...")
        doc = Document(DOCUMENT_PATH)
        full_text = '\n'.join(p.text for p in doc.paragraphs if p.text.strip())
        print(f"✓ Document loaded ({len(full_text)} characters)")

        print("🔪 Creating chunks with overlap...")
        document_chunks = create_chunks(full_text, chunk_size=300, overlap=50)
        print(f"✓ Created {len(document_chunks)} chunks")

        print("🧮 Generating embeddings...")
        embeddings = embedding_model.encode(document_chunks, convert_to_numpy=True)
        print(f"✓ Generated embeddings (dimension: {embeddings.shape[1]})")

        print("🗂️ Creating FAISS vector index...")
        dimension = embeddings.shape[1]
        vector_db = faiss.IndexFlatL2(dimension)
        vector_db.add(embeddings.astype(np.float32))
        print(f"✓ FAISS index created with {vector_db.ntotal} vectors")
        print("✅ Vector database ready for SEMANTIC SEARCH!\n")
    except Exception as e:
        print(f"❌ Error loading document: {e}")
        import traceback
        traceback.print_exc()

# ─────────────────────────────────────────────
# Shared tool functions
# ─────────────────────────────────────────────
def get_current_time() -> str:
    """Get the current date and time"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def get_weather(city: str) -> str:
    """Get real-time weather for any city using Open-Meteo"""
    try:
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json"
        geo_data = requests.get(geo_url, timeout=5).json()

        if not geo_data.get("results"):
            return f"City '{city}' not found. Please try another city name."

        location = geo_data["results"][0]
        lat, lon = location["latitude"], location["longitude"]
        city_name = location["name"]
        country = location.get("country", "")

        weather_url = (
            f"https://api.open-meteo.com/v1/forecast"
            f"?latitude={lat}&longitude={lon}"
            f"&current=temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m"
            f"&temperature_unit=fahrenheit"
        )
        current = requests.get(weather_url, timeout=5).json()["current"]

        weather_codes = {
            0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
            45: "Foggy", 51: "Light drizzle", 61: "Slight rain", 63: "Moderate rain",
            65: "Heavy rain", 71: "Slight snow", 80: "Rain showers", 95: "Thunderstorm",
        }
        condition = weather_codes.get(current["weather_code"], "Unknown")

        return (
            f"Weather in {city_name}, {country}: {condition}, "
            f"Temperature: {current['temperature_2m']}°F, "
            f"Humidity: {current['relative_humidity_2m']}%, "
            f"Wind: {current['wind_speed_10m']} mph"
        )
    except Exception as e:
        return f"Error fetching weather: {str(e)}"

def get_github_info(info_type: str = "account") -> str:
    """Get GitHub info via MCP - account details or repositories"""
    if info_type == "repos":
        return get_github_repos()
    return get_github_account_info()

def search_employee_document(query: str) -> str:
    """Semantic search over the Muthu Mushrooms employee rules document"""
    if not embedding_model or not vector_db or not document_chunks:
        return "Document database not initialized. Please restart the server."
    try:
        query_embedding = embedding_model.encode([query], convert_to_numpy=True).astype(np.float32)
        distances, indices = vector_db.search(query_embedding, k=3)

        if indices[0][0] == -1:
            return f"No relevant information found for '{query}'."

        chunks = [document_chunks[i] for i in indices[0] if i != -1]
        result = "\n\n".join(chunks)
        if len(result) > 1500:
            result = result[:1500] + "\n\n[... truncated]"
        return f"📚 Semantic search results:\n\n{result}"
    except Exception as e:
        return f"Search error: {str(e)}"
