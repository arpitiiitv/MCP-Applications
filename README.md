# MCP Applications 🚀

A collection of **Model Context Protocol (MCP) servers** providing specialized AI assistants and knowledge bases. This repository contains various MCP implementations that can be integrated with Claude Desktop and other MCP-compatible clients.

[![MCP](https://img.shields.io/badge/MCP-1.15.0-orange.svg)](https://modelcontextprotocol.io)
[![FastMCP](https://img.shields.io/badge/FastMCP-2.12.4-green.svg)](https://gofastmcp.com)
[![Python](https://img.shields.io/badge/Python-3.13+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 📋 Table of Contents

- [Overview](#overview)
- [Available Projects](#available-projects)
- [Quick Start](#quick-start)
- [Installation](#installation)
- [Usage](#usage)
- [Development](#development)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

This repository contains a growing collection of MCP servers, each designed to provide specialized knowledge and capabilities to AI assistants. Each project is self-contained with its own documentation, dependencies, and configuration.

### What is MCP?

The **Model Context Protocol (MCP)** is an open standard that enables AI assistants to securely connect to data sources and tools. MCP servers provide structured access to information and capabilities that can be used by AI models like Claude.

## 📁 Available Projects

### 🔥 **hello-arpit-mcp**
**Personal Knowledge Base for Arpit Tiwari**

A comprehensive MCP server providing detailed information about Arpit Tiwari's professional profile, including:

- **Professional Experience**: Current role at Turing as Sr. Data Scientist (LLM Engineer)
- **Technical Expertise**: Specialization in Generative AI, LangChain, LangGraph, CrewAI
- **Educational Background**: B.Tech in Computer Science from IIIT Vadodara
- **Skills & Certifications**: Comprehensive technical skills and professional certifications
- **Achievements**: Awards, recognitions, and notable accomplishments

**Quick Commands:**
```bash
# Development mode (with MCP Inspector)
uv run fastmcp dev hello-arpit-mcp/arpit_mcp_server.py

# Production mode
uv run fastmcp run hello-arpit-mcp/arpit_mcp_server.py

# Install in Claude Desktop
uv run fastmcp install claude-desktop hello-arpit-mcp/arpit_mcp_server.py
```

**Repository**: [`hello-arpit-mcp/`](./hello-arpit-mcp/)

---

### 🚧 **Coming Soon**
More MCP servers will be added to this collection, including:

- **Company Knowledge Bases**
- **Technical Documentation Servers**
- **API Integration Servers**
- **Database Query Servers**
- **Custom Tool Servers**

## 🚀 Quick Start

### Prerequisites

- **Python 3.13+**
- **[uv](https://docs.astral.sh/uv/) package manager**
- **[Claude Desktop](https://claude.ai/download)** (for integration)

### Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/arpitiiitv/MCP-Applications.git
   cd MCP-Applications
   ```

2. **Choose a project** and navigate to its directory:
   ```bash
   cd hello-arpit-mcp
   ```

3. **Set up the project** (see individual project READMEs for specific instructions):
   ```bash
   uv venv
   uv sync
   ```

4. **Test the MCP server**:
   ```bash
   # Development mode with inspector
   uv run fastmcp dev arpit_mcp_server.py
   
   # Or production mode
   uv run fastmcp run arpit_mcp_server.py
   ```

## 💻 Installation

### Claude Desktop Integration

Each MCP server can be installed in Claude Desktop:

```bash
# Navigate to the project directory
cd hello-arpit-mcp

# Install the MCP server
uv run fastmcp install claude-desktop arpit_mcp_server.py
```

### Manual Configuration

Alternatively, you can manually configure Claude Desktop by editing the configuration file:

**macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
**Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "Know_about_ArpitTiwari": {
      "command": "python",
      "args": ["/absolute/path/to/MCP-Applications/hello-arpit-mcp/arpit_mcp_server.py"],
      "env": {}
    }
  }
}
```

## 🎮 Usage

### In Claude Desktop

Once installed, you can interact with Claude Desktop and ask questions like:

- *"Tell me about Arpit Tiwari's professional background"*
- *"What are Arpit's technical skills in Generative AI?"*
- *"Show me Arpit's work experience and achievements"*

### Development Mode

Use development mode for debugging and testing:

```bash
uv run fastmcp dev <project>/<server_file>.py
```

This will:
- Start the MCP server
- Open MCP Inspector in your browser
- Allow real-time debugging and testing
- Show server logs and MCP protocol messages

## 🛠️ Development

### Project Structure

```
MCP-Applications/
├── hello-arpit-mcp/           # Personal knowledge base
│   ├── arpit_mcp_server.py    # Main server implementation
│   ├── about_arpit.json       # Profile data
│   ├── README.md              # Project documentation
│   ├── EXAMPLES.md            # Usage examples
│   ├── pyproject.toml         # Dependencies
│   └── ...
├── project-template/          # Template for new projects (coming soon)
├── docs/                      # Shared documentation (coming soon)
├── scripts/                   # Utility scripts (coming soon)
└── README.md                  # This file
```

### Adding New Projects

1. **Create a new directory** for your project
2. **Follow the project template** (coming soon)
3. **Implement your MCP server** using FastMCP
4. **Add comprehensive documentation**
5. **Test with MCP Inspector**
6. **Update this README** to include your project

### Development Guidelines

- **Use FastMCP framework** for consistency
- **Follow Python best practices** (PEP 8, type hints, docstrings)
- **Include comprehensive documentation**
- **Test with MCP Inspector** before deployment
- **Use semantic versioning** for releases

## 📚 Documentation

Each project contains its own comprehensive documentation:

- **README.md**: Project overview and quick start
- **EXAMPLES.md**: Usage examples and development patterns
- **CONTRIBUTING.md**: Contributing guidelines
- **CHANGELOG.md**: Project changelog

## 🤝 Contributing

We welcome contributions! Please see individual project `CONTRIBUTING.md` files for specific guidelines.

### General Guidelines

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Follow coding standards** and add tests
4. **Update documentation** as needed
5. **Submit a pull request**

### Development Setup

```bash
# Clone your fork
git clone https://github.com/your-username/MCP-Applications.git
cd MCP-Applications

# Create a new project
mkdir my-new-mcp-project
cd my-new-mcp-project

# Follow the project template (coming soon)
```

## 🔗 Resources

- **[Model Context Protocol](https://modelcontextprotocol.io)** - Official MCP documentation
- **[FastMCP](https://gofastmcp.com)** - FastMCP framework documentation
- **[Claude Desktop](https://claude.ai/download)** - Download Claude Desktop
- **[MCP Inspector](https://gofastmcp.com/inspector)** - Debug MCP servers

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📞 Contact

**Arpit Tiwari**
- 📧 Email: [arpitbittu143@gmail.com](mailto:arpitbittu143@gmail.com)
- 💼 LinkedIn: [arpit-tiwari-4a5538190](https://linkedin.com/in/arpit-tiwari-4a5538190)
- 🐙 GitHub: [@arpitiiitv](https://github.com/arpitiiitv)

## 🙏 Acknowledgments

- [Anthropic](https://anthropic.com) for Claude and MCP protocol
- [FastMCP](https://gofastmcp.com) for the excellent MCP framework
- [Model Context Protocol](https://modelcontextprotocol.io) community

---

**Made with ❤️ by Arpit Tiwari**

*Building the future of AI assistants, one MCP server at a time.*
