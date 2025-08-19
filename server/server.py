#!/usr/bin/env python3
"""
MCP Server implementation with basic tools and resources using FastMCP.
"""

from mcp.server.fastmcp import FastMCP


# Create the MCP server
mcp = FastMCP("example-server")


@mcp.resource("memory://example")
async def get_example_resource():
    """Example resource that returns some text."""
    return "This is example content from the MCP server."


@mcp.tool()
async def echo(text: str) -> str:
    """Echo back the input text."""
    return f"Echo: {text}"


@mcp.tool()
async def add_numbers(a: float, b: float) -> str:
    """Add two numbers together."""
    result = a + b
    return f"Result: {a} + {b} = {result}"


if __name__ == "__main__":
    mcp.run()