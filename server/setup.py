from setuptools import setup, find_packages

setup(
    name="mcp-server-example",
    version="1.0.0",
    description="Example MCP Server implementation",
    author="Your Name",
    author_email="your.email@example.com",
    packages=find_packages(),
    install_requires=[
        "mcp>=1.0.0",
        "pydantic>=2.0.0"
    ],
    entry_points={
        "console_scripts": [
            "mcp-server=server:main"
        ]
    },
    python_requires=">=3.8"
)