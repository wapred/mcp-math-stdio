import asyncio
import sys
from pathlib import Path

from mcp.client.stdio import StdioServerParameters, stdio_client
from mcp.client.session import ClientSession
import mcp.types as types

# Project root (parent of client/) so server/math_server.py resolves
PROJECT_ROOT = Path(__file__).resolve().parent.parent


def print_tool_result(result: types.CallToolResult) -> None:
    """Print a CallToolResult in a readable way."""
    if result.isError:
        print("  Error")
    for block in result.content:
        if getattr(block, "text", None) is not None:
            print(f"  {block.text}")


async def main():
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
            print("Available tools on MCP server:")
            for t in tools_result.tools:
                print(f"  - {t.name}: {t.inputSchema}: {t.execution}: {t.description or ''}")
            print()

            # Example tool calls
            result_add = await session.call_tool("add", {"a": 10, "b": 2})
            print("10 + 2 =", end=" ")
            print_tool_result(result_add)

            result_mul = await session.call_tool("multiply", {"a": 6, "b": 7})
            print("6 * 7 =", end=" ")
            print_tool_result(result_mul)


if __name__ == "__main__":
    asyncio.run(main())
