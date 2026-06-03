from mcp.server.fastmcp import FastMCP
from tools import get_current_time, get_weather, search_employee_document, get_github_info, load_vector_db

# Load vector DB once on startup
load_vector_db()

# Initialize MCP server
mcp = FastMCP("muthu-mushrooms-chatbot")

@mcp.tool()
def current_time() -> str:
    """Get the current date and time in YYYY-MM-DD HH:MM:SS format."""
    return get_current_time()

@mcp.tool()
def weather(city: str) -> str:
    """Get real-time weather for any city in the world.

    Args:
        city: City name e.g. 'London', 'Tokyo', 'Mumbai'
    """
    return get_weather(city)

@mcp.tool()
def github_info(info_type: str = "account") -> str:
    """Get GitHub account details or repositories.

    Args:
        info_type: 'account' for profile details, 'repos' for repository list
    """
    return get_github_info(info_type)

@mcp.tool()
def search_employee_rules(query: str) -> str:
    """Semantic search over the Muthu Mushrooms Employee Rules & Code of Conduct document.
    Use for questions about hygiene, PPE, safety, emergency procedures, workplace conduct etc.

    Args:
        query: Natural language query e.g. 'handwashing requirements', 'emergency evacuation'
    """
    return search_employee_document(query)

if __name__ == "__main__":
    mcp.run()
