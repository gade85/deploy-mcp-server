import mcp.server.fastmcp # pyright: ignore[reportMissingImports]
mcp = mcp.server.fastmcp.FastMCP('Demo')

@mcp.tool()
def add(a: int, b: int) -> int:
   """ adding two numbers"""
   return a + b
