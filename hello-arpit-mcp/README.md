# Hello Arpit MCP 🚀

[![Python](https://img.shields.io/badge/Python-3.13+-blue.svg)](https://python.org)
[![FastMCP](https://img.shields.io/badge/FastMCP-2.12.4-green.svg)](https://gofastmcp.com)
[![MCP](https://img.shields.io/badge/MCP-1.15.0-orange.svg)](https://modelcontextprotocol.io)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A comprehensive **Model Context Protocol (MCP) server** that provides detailed information about **Arpit Tiwari**, a Senior Data Scientist specializing in Generative AI and LLM Engineering. This server enables Claude Desktop and other MCP clients to access Arpit's professional profile, experience, skills, and achievements.

## 📋 Table of Contents

- [About](#about)
- [Features](#features)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Claude Desktop Integration](#claude-desktop-integration)
- [Development](#development)
- [API Reference](#api-reference)
- [Contributing](#contributing)
- [License](#license)

## 🎯 About

This MCP server serves as a comprehensive knowledge base about **Arpit Tiwari**, providing:

- **Professional Experience**: Current role at Turing as Sr. Data Scientist (LLM Engineer)
- **Technical Expertise**: Specialization in Generative AI, LangChain, LangGraph, CrewAI, and more
- **Educational Background**: B.Tech in Computer Science from IIIT Vadodara
- **Skills & Certifications**: Comprehensive list of technical skills and professional certifications
- **Achievements**: Awards, recognitions, and notable accomplishments
- **Contact Information**: Professional contact details and social links

## ✨ Features

- 🔧 **MCP Protocol Compliance**: Full compatibility with Model Context Protocol standards
- 🚀 **FastMCP Integration**: Built with FastMCP framework for optimal performance
- 📊 **Comprehensive Data**: Detailed JSON-based profile information
- 🛡️ **Error Handling**: Robust error handling with fallback responses
- 📝 **Type Hints**: Full Python type annotations for better code quality
- 🔍 **Detailed Documentation**: Comprehensive docstrings and comments

## 📁 Project Structure

```
hello-arpit-mcp/
├── arpit_mcp_server.py    # Main MCP server implementation
├── about_arpit.json        # Comprehensive profile data (JSON)
├── pyproject.toml          # Project configuration and dependencies
├── uv.lock                 # Dependency lock file
├── .python-version         # Python version specification
├── .gitignore             # Git ignore rules
├── README.md              # This file
├── EXAMPLES.md            # Usage examples and development guide
├── CONTRIBUTING.md         # Contributing guidelines
├── CHANGELOG.md           # Project changelog
├── LICENSE                # MIT License
└── .venv/                 # Virtual environment (not tracked)
```

## 🚀 Installation

### Prerequisites

- Python 3.13 or higher
- [uv](https://docs.astral.sh/uv/) package manager
- [Claude Desktop](https://claude.ai/download) (for integration)

### Setup

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd hello-arpit-mcp
   ```

2. **Create virtual environment and install dependencies**:
   ```bash
   uv venv
   uv sync
   ```

3. **Activate the virtual environment**:
   ```bash
   source .venv/bin/activate  # On macOS/Linux
   # or
   .venv\Scripts\activate     # On Windows
   ```

4. **Test the server**:
   ```bash
   python arpit_mcp_server.py
   ```

## 💻 Usage

### Running the MCP Server

#### Development Mode (with MCP Inspector for debugging)
```bash
# Run with MCP inspector for debugging
uv run fastmcp dev arpit_mcp_server.py
```

#### Production Mode (server running)
```bash
# Run the server directly
uv run fastmcp run arpit_mcp_server.py
```

#### Alternative: Direct Python execution
```bash
# Activate virtual environment
source .venv/bin/activate

# Run the server
python arpit_mcp_server.py
```

The server will start and display:
```
╭────────────────────────────────────────────────────────────────────────────╮
│                                                                            │
│        _ __ ___  _____           __  __  _____________    ____    ____     │
│       _ __ ___ .'____/___ ______/ /_/  |/  / ____/ __ \  |___ \  / __ \    │
│      _ __ ___ / /_  / __ `/ ___/ __/ /|_/ / /   / /_/ /  ___/ / / / / /    │
│     _ __ ___ / __/ / /_/ (__  ) /_/ /  / / /___/ ____/  /  __/_/ /_/ /     │
│    _ __ ___ /_/    \____/____/\__/_/  /_/\____/_/      /_____(*)____/      │
│                                                                            │
│                                                                            │
│                                FastMCP  2.0                                │
│                                                                            │
│                                                                            │
│                 🖥️  Server name:     Know_about_ArpitTiwari                 │
│                 📦 Transport:       STDIO                                  │
│                                                                            │
│                 🏎️  FastMCP version: 2.12.4                                 │
│                 🤝 MCP SDK version: 1.15.0                                 │
│                                                                            │
│                 📚 Docs:            https://gofastmcp.com                  │
│                 🚀 Deploy:          https://fastmcp.cloud                  │
│                                                                            │
╰────────────────────────────────────────────────────────────────────────────╯
```

## 🖥️ Claude Desktop Integration

### Installation

Install the MCP server in Claude Desktop:

```bash
uv run fastmcp install claude-desktop arpit_mcp_server.py
```

### Usage in Claude Desktop

Once installed, you can interact with Claude Desktop and ask questions like:

- *"Tell me about Arpit Tiwari's professional background"*
- *"What are Arpit's technical skills in Generative AI?"*
- *"Show me Arpit's work experience and achievements"*
- *"What certifications does Arpit have?"*
- *"How can I contact Arpit Tiwari?"*

Claude will automatically use the MCP server to fetch comprehensive information about Arpit Tiwari.

### Manual Configuration (Alternative)

If automatic installation doesn't work, you can manually configure Claude Desktop:

1. **Find Claude Desktop configuration file**:
   - **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
   - **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

2. **Add MCP server configuration**:
   ```json
   {
     "mcpServers": {
       "Know_about_ArpitTiwari": {
         "command": "python",
         "args": ["/path/to/hello-arpit-mcp/arpit_mcp_server.py"],
         "env": {}
       }
     }
   }
   ```

3. **Restart Claude Desktop**

## 🛠️ Development

### Project Setup

```bash
# Clone and setup
git clone <repository-url>
cd hello-arpit-mcp

# Create virtual environment
uv venv
source .venv/bin/activate

# Install dependencies
uv sync

# Install development dependencies
uv add --dev pytest black flake8 mypy
```

### Code Quality

```bash
# Format code
black arpit_mcp_server.py

# Lint code
flake8 arpit_mcp_server.py

# Type checking
mypy arpit_mcp_server.py

# Run tests (if available)
pytest
```

### Adding New Features

1. **Modify `arpit_mcp_server.py`** to add new tools or functionality
2. **Update `about_arpit.json`** to add new profile information
3. **Test the changes**:
   ```bash
   # Development mode with inspector
   uv run fastmcp dev arpit_mcp_server.py
   
   # Or production mode
   uv run fastmcp run arpit_mcp_server.py
   ```
4. **Reinstall in Claude Desktop**:
   ```bash
   uv run fastmcp install claude-desktop arpit_mcp_server.py
   ```

## 📚 API Reference

### Tools

#### `know_about_arpit() -> str`

Returns comprehensive profile data about Arpit Tiwari in JSON format.

**Returns:**
- `str`: JSON-formatted string containing detailed profile information

**Example Response:**
```json
{
  "name": "Arpit Tiwari",
  "title": "Sr. Data Scientist (LLM Engineer)",
  "contact": {
    "email": "arpitbittu143@gmail.com",
    "phone": "+91 79056 55394",
    "linkedin": "https://linkedin.com/in/arpit-tiwari-4a5538190"
  },
  "profile": "Senior Data Scientist with 4.8 years of experience...",
  "experience": [...],
  "skills": {...},
  "certifications": [...],
  "awards": [...]
}
```

### Error Handling

The server includes comprehensive error handling:

- **File Not Found**: Returns error message if `about_arpit.json` is missing
- **JSON Decode Error**: Handles malformed JSON gracefully
- **General Exceptions**: Provides fallback response for any other errors

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Commit your changes**: `git commit -m 'Add amazing feature'`
4. **Push to the branch**: `git push origin feature/amazing-feature`
5. **Open a Pull Request**

### Development Guidelines

- Follow PEP 8 style guidelines
- Add type hints to all functions
- Include comprehensive docstrings
- Test your changes thoroughly
- Update documentation as needed

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📞 Contact

**Arpit Tiwari**
- 📧 Email: [arpitbittu143@gmail.com](mailto:arpitbittu143@gmail.com)
- 💼 LinkedIn: [arpit-tiwari-4a5538190](https://linkedin.com/in/arpit-tiwari-4a5538190)
- 📱 Phone: +91 79056 55394

## 🙏 Acknowledgments

- [FastMCP](https://gofastmcp.com) for the excellent MCP framework
- [Anthropic](https://anthropic.com) for Claude and MCP protocol
- [Model Context Protocol](https://modelcontextprotocol.io) community

---

**Made with ❤️ by Arpit Tiwari**