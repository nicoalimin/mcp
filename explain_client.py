#!/usr/bin/env python3
"""
Simple explanation of how MCP Client works with detailed comments.
"""

import asyncio
import sys
from mcp import StdioServerParameters, ClientSession
import mcp


async def explain_mcp_client():
    """
    This function shows EXACTLY what the MCP client does, step by step.
    """
    
    print("🤖 MCP Client Explanation - Step by Step")
    print("=" * 50)
    
    # STEP 1: Set up connection parameters
    print("\n📋 STEP 1: Prepare to connect to server")
    print("   The client needs to know:")
    print("   - What command to run (python3)")
    print("   - What script to run (../server/simple_server.py)")
    
    server_params = StdioServerParameters(
        command=sys.executable,  # This is python3
        args=["../server/simple_server.py"]  # This is the server script
    )
    print("   ✅ Connection parameters ready")
    
    
    # STEP 2: Start the server process
    print("\n🚀 STEP 2: Start the server process")
    print("   The client starts the server like running:")
    print("   $ python3 ../server/simple_server.py")
    print("   Then connects to its input/output streams")
    
    stdio_transport = mcp.stdio_client(server_params)
    read_stream, write_stream = await stdio_transport.__aenter__()
    print("   ✅ Server started and connected via stdin/stdout")
    
    
    # STEP 3: Create a session
    print("\n🤝 STEP 3: Create communication session")
    print("   A session handles sending/receiving messages")
    
    session = ClientSession(read_stream, write_stream)
    await session.initialize()
    print("   ✅ Session initialized - ready to communicate!")
    
    
    # STEP 4: Ask "What resources do you have?"
    print("\n📦 STEP 4: Ask server 'What resources do you have?'")
    print("   Resources are like files or data the server can provide")
    
    try:
        resources_result = await session.list_resources()
        resources = resources_result.resources
        print(f"   Server says: 'I have {len(resources)} resources:'")
        
        for resource in resources:
            print(f"   - {getattr(resource, 'name', 'Unknown')}: {resource.uri}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    
    # STEP 5: Read a resource
    print("\n📖 STEP 5: Ask server 'Give me that resource'")
    if resources:
        try:
            resource_uri = str(resources[0].uri)
            print(f"   Client asks: 'Give me the content of {resource_uri}'")
            
            resource_result = await session.read_resource(resource_uri)
            if hasattr(resource_result, 'contents') and resource_result.contents:
                content = resource_result.contents[0].text
                print(f"   Server responds: '{content}'")
            else:
                print(f"   Server responds: {resource_result}")
        except Exception as e:
            print(f"   ❌ Error reading resource: {e}")
    
    
    # STEP 6: Ask "What tools do you have?"
    print("\n🔧 STEP 6: Ask server 'What tools can you run?'")
    print("   Tools are like functions the server can execute")
    
    try:
        tools_result = await session.list_tools()
        tools = tools_result.tools
        print(f"   Server says: 'I have {len(tools)} tools:'")
        
        for tool in tools:
            print(f"   - {tool.name}: {tool.description}")
    except Exception as e:
        print(f"   ❌ Error listing tools: {e}")
    
    
    # STEP 7: Use a tool
    print("\n⚡ STEP 7: Ask server 'Please run this tool for me'")
    if tools:
        try:
            print("   Client asks: 'Please run the echo tool with text Hello!'")
            
            tool_result = await session.call_tool("echo", {"text": "Hello from client!"})
            if tool_result.content and len(tool_result.content) > 0:
                response = tool_result.content[0].text
                print(f"   Server responds: '{response}'")
            else:
                print(f"   Server responds: {tool_result.content}")
        except Exception as e:
            print(f"   ❌ Error calling tool: {e}")
    
    
    # STEP 8: Clean up
    print("\n🧹 STEP 8: Clean up and close connection")
    await session.close()
    print("   ✅ Connection closed")
    
    print("\n" + "=" * 50)
    print("🎉 That's exactly what the MCP client does!")
    print("\nSUMMARY:")
    print("1. Start a server process")
    print("2. Connect to it via stdin/stdout")  
    print("3. Ask what resources it has")
    print("4. Read those resources")
    print("5. Ask what tools it has") 
    print("6. Call those tools")
    print("7. Close the connection")


if __name__ == "__main__":
    asyncio.run(explain_mcp_client())