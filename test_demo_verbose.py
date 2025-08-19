#!/usr/bin/env python3
"""
Working example showing exactly how MCP client and server communicate.
This bypasses the MCP library issues and shows the raw communication.
"""

import subprocess
import json
import sys
import os
import time

def run_server_test():
    """Show how to run server and client manually."""
    
    print("🤖 MCP Client/Server Communication Example")
    print("=" * 50)
    
    # Get server path
    server_script = os.path.join(os.path.dirname(__file__), "server", "simple_server.py")
    
    print(f"\n📋 STEP 1: Starting the MCP server")
    print(f"   Command: python3 {server_script}")
    
    # Start the server process
    server_process = subprocess.Popen(
        [sys.executable, server_script],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        bufsize=0
    )
    
    def send_message(message_dict):
        """Send a JSON message to the server."""
        message = json.dumps(message_dict)
        print(f"\n📤 CLIENT SENDS: {message}")
        server_process.stdin.write(message + "\n")
        server_process.stdin.flush()
        
        # Read response
        response_line = server_process.stdout.readline()
        if response_line.strip():
            response = json.loads(response_line.strip())
            print(f"📥 SERVER REPLIES: {json.dumps(response, indent=2)}")
            return response
        return None
    
    try:
        print("\n🤝 STEP 2: Initialize connection")
        init_response = send_message({
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2025-06-18",
                "capabilities": {},
                "clientInfo": {
                    "name": "demo-client",
                    "version": "1.0.0"
                }
            }
        })
        
        if init_response:
            server_name = init_response.get("result", {}).get("serverInfo", {}).get("name", "Unknown")
            print(f"✅ Connected to server: {server_name}")
        
        print("\n📦 STEP 3: List available resources")
        resources_response = send_message({
            "jsonrpc": "2.0", 
            "id": 2,
            "method": "resources/list"
        })
        
        if resources_response and "result" in resources_response:
            resources = resources_response["result"].get("resources", [])
            print(f"✅ Found {len(resources)} resources")
        
        print("\n🔧 STEP 4: List available tools")
        tools_response = send_message({
            "jsonrpc": "2.0",
            "id": 3, 
            "method": "tools/list"
        })
        
        if tools_response and "result" in tools_response:
            tools = tools_response["result"].get("tools", [])
            print(f"✅ Found {len(tools)} tools:")
            for tool in tools:
                print(f"   - {tool['name']}: {tool['description']}")
        
        print("\n⚡ STEP 5: Call the echo tool")
        echo_response = send_message({
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {
                "name": "echo",
                "arguments": {
                    "text": "Hello from working example!"
                }
            }
        })
        
        if echo_response and "result" in echo_response:
            content = echo_response["result"].get("content", [])
            if content:
                print(f"✅ Echo result: {content[0]['text']}")
        
        print("\n🧮 STEP 6: Call the add_numbers tool")
        math_response = send_message({
            "jsonrpc": "2.0",
            "id": 5,
            "method": "tools/call", 
            "params": {
                "name": "add_numbers",
                "arguments": {
                    "a": 25,
                    "b": 17
                }
            }
        })
        
        if math_response and "result" in math_response:
            content = math_response["result"].get("content", [])
            if content:
                print(f"✅ Math result: {content[0]['text']}")
        
        print(f"\n🎉 SUCCESS! All steps completed!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        stderr_output = server_process.stderr.read()
        if stderr_output:
            print(f"Server error: {stderr_output}")
    
    finally:
        # Clean up
        server_process.terminate()
        server_process.wait()
        print(f"\n🧹 Server stopped")

def show_manual_commands():
    """Show manual commands to run server and client."""
    
    print(f"\n📋 HOW TO RUN MANUALLY:")
    print(f"=" * 30)
    
    print(f"\n🏪 RUNNING SERVER STANDALONE:")
    print(f"   cd server")
    print(f"   python3 simple_server.py")
    print(f"   # Server waits for JSON messages on stdin")
    
    print(f"\n🤵 TESTING SERVER WITH MANUAL INPUT:")
    print(f"   # In another terminal, send JSON:")
    print(f"   echo '{{\"jsonrpc\": \"2.0\", \"id\": 1, \"method\": \"tools/list\"}}' | python3 server/simple_server.py")
    
    print(f"\n💡 OR USE OUR TEST SCRIPT:")
    print(f"   python3 test_demo.py")
    
    print(f"\n🎯 WHAT THE CLIENT DOES:")
    print(f"   1. Starts server process")
    print(f"   2. Sends JSON messages via stdin")
    print(f"   3. Reads JSON responses via stdout")
    print(f"   4. Closes server when done")

if __name__ == "__main__":
    run_server_test()
    show_manual_commands()