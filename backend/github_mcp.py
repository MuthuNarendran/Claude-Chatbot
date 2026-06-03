import os
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def _call_github_tool(tool_name: str, tool_input: dict) -> str:
    """Connect to GitHub MCP server via stdio and call a tool"""
    token = os.getenv("GITHUB_TOKEN")
    if not token or token == "your-github-personal-access-token-here":
        return "GITHUB_TOKEN is not set. Please add it to your .env file."

    server_params = StdioServerParameters(
        command="npx",
        args=["-y", "@modelcontextprotocol/server-github"],
        env={**os.environ, "GITHUB_PERSONAL_ACCESS_TOKEN": token}
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            result = await session.call_tool(tool_name, tool_input)
            if result.content:
                return result.content[0].text
            return "No result returned from GitHub."


def get_github_account_info() -> str:
    """Get authenticated GitHub user's account details via MCP"""
    return asyncio.run(_call_github_tool("get_me", {}))


def get_github_repos() -> str:
    """List authenticated user's GitHub repositories via MCP"""
    return asyncio.run(_call_github_tool("list_repositories", {
        "visibility": "all",
        "sort": "updated",
        "per_page": 10
    }))
