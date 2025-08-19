# MCP Server and Client Example

This project demonstrates a basic implementation of a Model Context Protocol (MCP) server and client in Python.

## Structure

```
mcp/
├── server/
│   ├── server.py          # FastMCP Server implementation
│   ├── simple_server.py   # Basic JSON-RPC MCP Server (working)
│   ├── requirements.txt   # Server dependencies
│   └── setup.py          # Server package setup
├── client/
│   ├── client.py          # MCP Client implementation
│   ├── requirements.txt   # Client dependencies
│   └── setup.py          # Client package setup
├── test_demo.py          # Working demonstration script
└── README.md             # This file
```

## Server Features

The MCP server provides:
- **Resources**: Example resource accessible via `memory://example`
- **Tools**:
  - `echo`: Echo back input text
  - `add_numbers`: Add two numbers together

## Installation

### Install Dependencies
```bash
pip install -r server/requirements.txt
pip install -r client/requirements.txt
```

## Usage

### Running the Test Demo (Recommended)
The test script demonstrates full MCP functionality:
```bash
python3 test_demo.py
```

This will:
1. Start the MCP server
2. Test initialization
3. List and read resources
4. List and call tools
5. Display results for all operations

### Running the Simple Server Manually
```bash
cd server
python3 simple_server.py
```

The server communicates via JSON-RPC over stdin/stdout. Example messages:

**Initialize:**
```json
{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "test-client", "version": "1.0.0"}}}
```

**List Tools:**
```json
{"jsonrpc": "2.0", "id": 2, "method": "tools/list"}
```

**Call Tool:**
```json
{"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "echo", "arguments": {"text": "Hello!"}}}
```

### Client Implementation Notes

The `client/client.py` contains an MCP client implementation using the official MCP Python library. The client demonstrates how to:
- Connect to MCP servers via stdio transport
- List and read resources
- List and call tools
- Handle responses

## Requirements

- Python 3.8+
- MCP library (>=1.0.0)
- Pydantic (>=2.0.0)

## Examples

### Successful Test Output
```
🚀 Testing MCP Server

📋 Test 1: Initialize server
✅ Server initialized: simple-example-server

📋 Test 2: List resources
✅ Found 1 resources:
  - Example Resource: memory://example

📖 Test 3: Read resource
✅ Resource content: This is example content from the simple MCP server.

🔧 Test 4: List tools
✅ Found 2 tools:
  - echo: Echo back the input text
  - add_numbers: Add two numbers together

🚀 Test 5: Call echo tool
✅ Echo result: Echo: Hello, MCP!

🚀 Test 6: Call add_numbers tool
✅ Addition result: Result: 15 + 27 = 42

🎉 All tests completed successfully!
```