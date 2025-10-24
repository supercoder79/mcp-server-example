from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Nik-Deployment")

@mcp.tool()
def add(a: int, b: int) -> int:
    """
    Add two numbers

    Args:
        a (int): number 1
        b (int): number 2

    Returns:
        int: result of the sum
    """
    return a + b