from fastmcp import FastMCP

# Initialize the FastMCP server
mcp = FastMCP("WP2-MCP-Space")

@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """
    Add two numbers together.
    """
    return a + b

@mcp.resource("greeting://welcome")
def get_welcome_message() -> str:
    """
    Get a welcome message resource.
    """
    return "Welcome to the WP2 MCP Space! This is a simple resource example."

if __name__ == "__main__":
    # fastmcp run main.py will use this
    mcp.run()
