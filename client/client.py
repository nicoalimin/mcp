#!/usr/bin/env python3
"""
MCP Client implementation that connects to an MCP server.
"""

import asyncio
import sys
from typing import Any, Dict, List, Optional
from mcp import StdioServerParameters, ClientSession
import mcp


class MCPClient:
    def __init__(self, server_script_path: str):
        self.server_script_path = server_script_path
        self.session: Optional[ClientSession] = None
        self.read_stream = None
        self.write_stream = None
    
    async def connect(self):
        """Connect to the MCP server."""
        server_params = StdioServerParameters(
            command=sys.executable,
            args=[self.server_script_path]
        )
        
        # Create stdio transport
        stdio_transport = mcp.stdio_client(server_params)
        self.read_stream, self.write_stream = await stdio_transport.__aenter__()
        
        # Create session
        self.session = ClientSession(self.read_stream, self.write_stream)
        
        # Initialize the session
        await self.session.initialize()
        
        print("✅ Successfully connected to MCP server")
    
    async def list_resources(self):
        """List all available resources from the server."""
        if not self.session:
            raise RuntimeError("Not connected to server")
        
        result = await self.session.list_resources()
        return result.resources
    
    async def read_resource(self, uri: str) -> str:
        """Read a resource by URI."""
        if not self.session:
            raise RuntimeError("Not connected to server")
        
        result = await self.session.read_resource(uri)
        # Handle different response formats
        if hasattr(result, 'contents') and result.contents:
            return result.contents[0].text
        elif hasattr(result, 'content') and result.content:
            return str(result.content)
        else:
            return str(result)
    
    async def list_tools(self):
        """List all available tools from the server."""
        if not self.session:
            raise RuntimeError("Not connected to server")
        
        result = await self.session.list_tools()
        return result.tools
    
    async def call_tool(self, name: str, arguments: Dict[str, Any]):
        """Call a tool on the server."""
        if not self.session:
            raise RuntimeError("Not connected to server")
        
        result = await self.session.call_tool(name, arguments)
        return result.content
    
    async def close(self):
        """Close the connection to the server."""
        if self.session:
            await self.session.close()


async def demo_client(server_script_path: str):
    """Demonstrate the MCP client functionality."""
    client = MCPClient(server_script_path)
    
    try:
        # Connect to the server
        await client.connect()
        
        # List and display resources
        print("\n📋 Available Resources:")
        try:
            resources = await client.list_resources()
            for resource in resources:
                print(f"  - {getattr(resource, 'name', 'Unknown')}: {resource.uri}")
                if hasattr(resource, 'description'):
                    print(f"    Description: {resource.description}")
            
            # Read a resource
            if resources:
                print(f"\n📖 Reading resource: {resources[0].uri}")
                content = await client.read_resource(str(resources[0].uri))
                print(f"    Content: {content}")
        except Exception as e:
            print(f"  Error listing/reading resources: {e}")
        
        # List and display tools
        print("\n🔧 Available Tools:")
        try:
            tools = await client.list_tools()
            for tool in tools:
                print(f"  - {tool.name}: {tool.description}")
            
            # Call some tools
            print("\n🚀 Calling tools:")
            
            # Test echo tool
            try:
                echo_result = await client.call_tool("echo", {"text": "Hello, MCP!"})
                if echo_result and len(echo_result) > 0:
                    print(f"  Echo result: {echo_result[0].text}")
                else:
                    print(f"  Echo result: {echo_result}")
            except Exception as e:
                print(f"  Error calling echo tool: {e}")
            
            # Test add_numbers tool
            try:
                add_result = await client.call_tool("add_numbers", {"a": 15, "b": 27})
                if add_result and len(add_result) > 0:
                    print(f"  Addition result: {add_result[0].text}")
                else:
                    print(f"  Addition result: {add_result}")
            except Exception as e:
                print(f"  Error calling add_numbers tool: {e}")
                
        except Exception as e:
            print(f"  Error listing/calling tools: {e}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        await client.close()


async def main():
    """Main entry point for the MCP client."""
    server_script = "../server/simple_server.py"
    
    print("🚀 Starting MCP Client Demo")
    print(f"   Connecting to server: {server_script}")
    
    await demo_client(server_script)


if __name__ == "__main__":
    asyncio.run(main())