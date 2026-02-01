"""
MCP math client: connects to the math server via stdio and calls all tools.
"""
import asyncio
import sys
from pathlib import Path

from mcp.client.stdio import StdioServerParameters, stdio_client
from mcp.client.session import ClientSession
import mcp.types as types

# Project root (parent of client/) so server/math_server.py resolves
PROJECT_ROOT = Path(__file__).resolve().parent.parent


def print_tool_result(name: str, result: types.CallToolResult) -> None:
    """Print a CallToolResult in a readable way."""
    if result.isError:
        print(f"  Error: {name} failed")
    for block in result.content:
        if getattr(block, "text", None) is not None:
            print(f"  {block.text}")
    if result.structuredContent:
        print(f"  (structured) {result.structuredContent}")


async def main() -> None:
    server_params = StdioServerParameters(
        command=sys.executable,
        args=["server/math_server.py"],
        cwd=PROJECT_ROOT,
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            # List all tools
            tools_result = await session.list_tools()
            print("Available tools on MCP math server:")
            print("-" * 40)
            for tool in tools_result.tools:
                print(f"  {tool.name}: {tool.description or '(no description)'}")
            print()

            # Call all four math tools and print results
            print("Tool results:")
            print("-" * 40)

            result = await session.call_tool("add", {"a": 10, "b": 2})
            print("add(10, 2)")
            print_tool_result("add", result)
            print()

            result = await session.call_tool("subtract", {"a": 10, "b": 3})
            print("subtract(10, 3)")
            print_tool_result("subtract", result)
            print()

            result = await session.call_tool("multiply", {"a": 6, "b": 7})
            print("multiply(6, 7)")
            print_tool_result("multiply", result)
            print()

            result = await session.call_tool("divide", {"a": 20, "b": 4})
            print("divide(20, 4)")
            print_tool_result("divide", result)
            print()

            print("Done.")


if __name__ == "__main__":
    asyncio.run(main())
