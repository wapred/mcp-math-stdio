# MCP Math Tools (stdio)

This project demonstrates a complete Model Context Protocol (MCP) setup using:
- MCP Server
- MCP Client
- stdio transport
- Math calculation tools

## Requirements
- Python 3.10+
- pip

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
Run the Client
python client/math_client.py
```

# Expected Output
Available tools: ['add', 'subtract', 'multiply', 'divide']
10 + 5 = 15
6 * 7 = 42
20 / 4 = 5

Architecture
Client (MCP)
   ↓ stdio
Server (MCP Tools)

Why stdio?

No network ports

Secure by default

Perfect for agent-based execution

Extensions

Add new tools

Swap stdio for HTTP transport

Integrate with LLM agents