# Development Examples

This document provides examples and usage patterns for the Hello Arpit MCP server.

## Basic Usage Examples

### 1. Running the Server

```bash
# Activate virtual environment
source .venv/bin/activate

# Run the MCP server
python arpit_mcp_server.py
```

### 2. Testing with MCP Client

```python
import json
import subprocess
import sys

def test_mcp_server():
    """Example of how to test the MCP server programmatically"""
    
    # Start the MCP server
    process = subprocess.Popen(
        [sys.executable, "arpit_mcp_server.py"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    
    try:
        # Initialize the MCP connection
        init_request = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {
                    "name": "test-client",
                    "version": "1.0.0"
                }
            }
        }
        
        process.stdin.write(json.dumps(init_request) + "\n")
        process.stdin.flush()
        
        # Read response
        response = process.stdout.readline()
        print("Initialize response:", response.strip())
        
        # Send initialized notification
        initialized_notification = {
            "jsonrpc": "2.0",
            "method": "notifications/initialized"
        }
        
        process.stdin.write(json.dumps(initialized_notification) + "\n")
        process.stdin.flush()
        
        # Call the tool
        tool_request = {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/call",
            "params": {
                "name": "know_about_arpit",
                "arguments": {}
            }
        }
        
        process.stdin.write(json.dumps(tool_request) + "\n")
        process.stdin.flush()
        
        # Read tool response
        tool_response = process.stdout.readline()
        print("Tool response:", tool_response.strip())
        
    finally:
        process.terminate()

if __name__ == "__main__":
    test_mcp_server()
```

### 3. FastMCP Development Commands

#### Development Mode (with MCP Inspector)
```bash
# Run with MCP inspector for debugging
uv run fastmcp dev arpit_mcp_server.py
```

#### Production Mode
```bash
# Run the server directly
uv run fastmcp run arpit_mcp_server.py
```

### 4. Claude Desktop Integration Examples

Once installed in Claude Desktop, you can ask questions like:

#### Professional Background
```
"Tell me about Arpit Tiwari's current role and responsibilities at Turing"
```

#### Technical Skills
```
"What are Arpit's expertise areas in Generative AI and LLM engineering?"
```

#### Experience Details
```
"Show me Arpit's work experience and key achievements at each company"
```

#### Contact Information
```
"How can I get in touch with Arpit Tiwari for professional opportunities?"
```

#### Certifications
```
"What certifications and training has Arpit completed in AI and ML?"
```

## Advanced Usage

### FastMCP Development Workflow

#### Debugging with MCP Inspector
```bash
# Start development server with inspector
uv run fastmcp dev arpit_mcp_server.py

# This will:
# - Start the MCP server
# - Open MCP inspector in browser
# - Allow real-time debugging and testing
# - Show server logs and MCP protocol messages
```

#### Production Server
```bash
# Run production server
uv run fastmcp run arpit_mcp_server.py

# This will:
# - Start the MCP server in production mode
# - Use STDIO transport
# - Ready for Claude Desktop integration
```

### Custom Tool Development

To add new tools to the MCP server:

```python
@mcp.tool()
def get_arpit_skills_by_category(category: str) -> str:
    """
    Get Arpit's skills filtered by category.
    
    Args:
        category: Skill category (e.g., 'generative_ai_llm', 'databases', 'languages')
    
    Returns:
        JSON string containing filtered skills
    """
    try:
        with open("about_arpit.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        
        skills = data.get("skills", {})
        if category in skills:
            return json.dumps({category: skills[category]}, indent=2)
        else:
            available_categories = list(skills.keys())
            return f"Category '{category}' not found. Available categories: {available_categories}"
            
    except Exception as e:
        return f"Error: {str(e)}"
```

### Error Handling Examples

The server handles various error scenarios:

```python
# File not found
if not os.path.exists("about_arpit.json"):
    return "Error: Profile data file not found"

# JSON parsing errors
try:
    data = json.load(f)
except json.JSONDecodeError as e:
    return f"Error: Invalid JSON format - {str(e)}"

# General exceptions
except Exception as e:
    return f"Error: {str(e)}"
```

## Configuration Examples

### Claude Desktop Configuration

Manual configuration example for `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "Know_about_ArpitTiwari": {
      "command": "python",
      "args": ["/absolute/path/to/hello-arpit-mcp/arpit_mcp_server.py"],
      "env": {
        "PYTHONPATH": "/absolute/path/to/hello-arpit-mcp"
      }
    }
  }
}
```

### Environment Variables

You can use environment variables for configuration:

```python
import os

# Get configuration from environment
DEBUG_MODE = os.getenv("MCP_DEBUG", "false").lower() == "true"
LOG_LEVEL = os.getenv("MCP_LOG_LEVEL", "INFO")
DATA_FILE = os.getenv("MCP_DATA_FILE", "about_arpit.json")
```

## Testing Examples

### Unit Testing

```python
import unittest
import json
import tempfile
import os
from arpit_mcp_server import know_about_arpit

class TestMCPServer(unittest.TestCase):
    
    def setUp(self):
        """Set up test fixtures"""
        self.test_data = {
            "name": "Test User",
            "title": "Test Title",
            "contact": {"email": "test@example.com"}
        }
        
        # Create temporary file
        self.temp_file = tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json')
        json.dump(self.test_data, self.temp_file)
        self.temp_file.close()
    
    def tearDown(self):
        """Clean up test fixtures"""
        os.unlink(self.temp_file.name)
    
    def test_know_about_arpit_success(self):
        """Test successful data retrieval"""
        # This would require mocking the file path
        result = know_about_arpit()
        self.assertIsInstance(result, str)
        self.assertIn("Arpit Tiwari", result)
    
    def test_know_about_arpit_file_not_found(self):
        """Test file not found scenario"""
        # Mock file not found
        result = know_about_arpit()
        self.assertIn("Error", result)

if __name__ == "__main__":
    unittest.main()
```

## Deployment Examples

### Docker Deployment

```dockerfile
FROM python:3.13-slim

WORKDIR /app

# Install uv
RUN pip install uv

# Copy project files
COPY pyproject.toml uv.lock ./
COPY arpit_mcp_server.py about_arpit.json ./

# Install dependencies
RUN uv sync --frozen

# Run the MCP server
CMD ["uv", "run", "python", "arpit_mcp_server.py"]
```

### Docker Compose

```yaml
version: '3.8'

services:
  arpit-mcp:
    build: .
    container_name: arpit-mcp-server
    restart: unless-stopped
    volumes:
      - ./about_arpit.json:/app/about_arpit.json:ro
    environment:
      - MCP_LOG_LEVEL=INFO
```

## Troubleshooting Examples

### Common Issues and Solutions

1. **Server won't start**
   ```bash
   # Check Python version
   python --version
   
   # Check dependencies
   uv sync
   
   # Test manually
   python main.py
   ```

2. **Claude Desktop can't connect**
   ```bash
   # Reinstall MCP server
   uv run fastmcp install claude-desktop main.py
   
   # Check configuration
   cat ~/Library/Application\ Support/Claude/claude_desktop_config.json
   ```

3. **JSON parsing errors**
   ```bash
   # Validate JSON file
   python -m json.tool about_arpit.json
   ```

## Performance Optimization

### Caching Example

```python
import functools
import time

@functools.lru_cache(maxsize=1)
def load_profile_data():
    """Load profile data with caching"""
    with open("about_arpit.json", "r", encoding="utf-8") as f:
        return json.load(f)

@mcp.tool()
def know_about_arpit_cached() -> str:
    """Cached version of profile data retrieval"""
    try:
        data = load_profile_data()
        return json.dumps(data, indent=2, ensure_ascii=False)
    except Exception as e:
        return f"Error: {str(e)}"
```

This comprehensive examples file provides developers with practical usage patterns, testing approaches, and deployment strategies for the Hello Arpit MCP server.
