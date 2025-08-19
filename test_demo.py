#!/usr/bin/env python3
"""
Simple test script to demonstrate MCP server functionality.
"""

import asyncio
import json
import subprocess
import sys
import os


async def test_server():
    """Test the MCP server by sending JSON-RPC messages."""
    print("🚀 Testing MCP Server")
    
    # Change to server directory
    server_path = os.path.join(os.path.dirname(__file__), "server", "simple_server.py")
    
    # Start the server process
    process = await asyncio.create_subprocess_exec(
        sys.executable, server_path,
        stdin=asyncio.subprocess.PIPE,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE
    )
    
    try:
        # Test 1: Initialize
        print("\n📋 Test 1: Initialize server")
        init_message = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2025-06-18",
                "capabilities": {},
                "clientInfo": {
                    "name": "test-client",
                    "version": "1.0.0"
                }
            }
        }
        
        await send_message(process, init_message)
        response = await receive_message(process)
        print(f"✅ Server initialized: {response.get('result', {}).get('serverInfo', {}).get('name', 'Unknown')}")
        
        # Test 2: List resources
        print("\n📋 Test 2: List resources")
        list_resources_message = {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "resources/list"
        }
        
        await send_message(process, list_resources_message)
        response = await receive_message(process)
        resources = response.get('result', {}).get('resources', [])
        print(f"✅ Found {len(resources)} resources:")
        for resource in resources:
            print(f"  - {resource.get('name', 'Unknown')}: {resource.get('uri', 'No URI')}")
        
        # Test 3: Read a resource
        if resources:
            print("\n📖 Test 3: Read resource")
            read_resource_message = {
                "jsonrpc": "2.0",
                "id": 3,
                "method": "resources/read",
                "params": {
                    "uri": resources[0]["uri"]
                }
            }
            
            await send_message(process, read_resource_message)
            response = await receive_message(process)
            contents = response.get('result', {}).get('contents', [])
            if contents:
                print(f"✅ Resource content: {contents[0].get('text', 'No text')}")
        
        # Test 4: List tools
        print("\n🔧 Test 4: List tools")
        list_tools_message = {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/list"
        }
        
        await send_message(process, list_tools_message)
        response = await receive_message(process)
        tools = response.get('result', {}).get('tools', [])
        print(f"✅ Found {len(tools)} tools:")
        for tool in tools:
            print(f"  - {tool.get('name', 'Unknown')}: {tool.get('description', 'No description')}")
        
        # Test 5: Call echo tool
        print("\n🚀 Test 5: Call echo tool")
        call_tool_message = {
            "jsonrpc": "2.0",
            "id": 5,
            "method": "tools/call",
            "params": {
                "name": "echo",
                "arguments": {
                    "text": "Hello, MCP!"
                }
            }
        }
        
        await send_message(process, call_tool_message)
        response = await receive_message(process)
        content = response.get('result', {}).get('content', [])
        if content:
            print(f"✅ Echo result: {content[0].get('text', 'No text')}")
        
        # Test 6: Call add_numbers tool
        print("\n🚀 Test 6: Call add_numbers tool")
        call_tool_message = {
            "jsonrpc": "2.0",
            "id": 6,
            "method": "tools/call",
            "params": {
                "name": "add_numbers",
                "arguments": {
                    "a": 15,
                    "b": 27
                }
            }
        }
        
        await send_message(process, call_tool_message)
        response = await receive_message(process)
        content = response.get('result', {}).get('content', [])
        if content:
            print(f"✅ Addition result: {content[0].get('text', 'No text')}")
        
        print(f"\n🎉 All tests completed successfully!")
        
    except Exception as e:
        print(f"❌ Error during testing: {e}")
        stderr = await process.stderr.read()
        if stderr:
            print(f"Server error: {stderr.decode()}")
    
    finally:
        # Clean up
        process.terminate()
        await process.wait()


async def send_message(process, message):
    """Send a JSON-RPC message to the process."""
    json_str = json.dumps(message)
    process.stdin.write(f"{json_str}\n".encode())
    await process.stdin.drain()


async def receive_message(process):
    """Receive a JSON-RPC message from the process."""
    line = await process.stdout.readline()
    return json.loads(line.decode().strip())


if __name__ == "__main__":
    asyncio.run(test_server())