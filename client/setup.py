from setuptools import setup, find_packages

setup(
    name="mcp-client-example",
    version="1.0.0", 
    description="Example MCP Client implementation",
    author="Your Name",
    author_email="your.email@example.com",
    packages=find_packages(),
    install_requires=[
        "mcp>=1.0.0",
        "pydantic>=2.0.0"
    ],
    entry_points={
        "console_scripts": [
            "mcp-client=client:main"
        ]
    },
    python_requires=">=3.8"
)