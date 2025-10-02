# Contributing to Hello Arpit MCP

Thank you for your interest in contributing to the Hello Arpit MCP project! This document provides guidelines and information for contributors.

## 🤝 How to Contribute

### Reporting Issues

If you find a bug or have a feature request:

1. **Check existing issues** to avoid duplicates
2. **Create a new issue** with:
   - Clear title and description
   - Steps to reproduce (for bugs)
   - Expected vs actual behavior
   - Environment details (OS, Python version, etc.)

### Making Changes

1. **Fork the repository**
2. **Create a feature branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make your changes** following the coding standards
4. **Test your changes** thoroughly
5. **Commit with clear messages**:
   ```bash
   git commit -m "Add: brief description of changes"
   ```
6. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```
7. **Create a Pull Request**

## 📋 Development Guidelines

### Code Style

- Follow **PEP 8** Python style guidelines
- Use **type hints** for all function parameters and return values
- Write **comprehensive docstrings** for all functions and classes
- Keep functions focused and single-purpose
- Use meaningful variable and function names

### Code Quality Checklist

- [ ] Code follows PEP 8 style guidelines
- [ ] All functions have type hints
- [ ] All functions have docstrings
- [ ] Error handling is implemented
- [ ] Code is tested (if applicable)
- [ ] Documentation is updated
- [ ] No hardcoded values (use constants or config)

### Example Code Structure

```python
from typing import Dict, Any, Optional
import json
import os

def example_function(param1: str, param2: Optional[int] = None) -> Dict[str, Any]:
    """
    Brief description of what the function does.
    
    Args:
        param1: Description of param1
        param2: Description of param2 (optional)
    
    Returns:
        Dictionary containing the result
    
    Raises:
        ValueError: If param1 is invalid
        FileNotFoundError: If required file is missing
    """
    # Implementation here
    pass
```

## 🧪 Testing

### Running Tests

```bash
# Install test dependencies
uv add --dev pytest pytest-cov

# Run tests
pytest

# Run with coverage
pytest --cov=main
```

### Writing Tests

- Write tests for new functionality
- Test both success and error cases
- Use descriptive test names
- Mock external dependencies when appropriate

### Example Test

```python
import unittest
from unittest.mock import patch, mock_open
from main import know_about_arpit

class TestMCPServer(unittest.TestCase):
    
    def test_know_about_arpit_success(self):
        """Test successful profile data retrieval"""
        mock_data = {"name": "Arpit Tiwari", "title": "Data Scientist"}
        
        with patch("builtins.open", mock_open(read_data=json.dumps(mock_data))):
            result = know_about_arpit()
            self.assertIn("Arpit Tiwari", result)
    
    def test_know_about_arpit_file_not_found(self):
        """Test file not found error handling"""
        with patch("builtins.open", side_effect=FileNotFoundError):
            result = know_about_arpit()
            self.assertIn("Error", result)
```

## 📚 Documentation

### Updating Documentation

- Update `README.md` for user-facing changes
- Update `EXAMPLES.md` for new usage patterns
- Update docstrings for code changes
- Add comments for complex logic

### Documentation Standards

- Use clear, concise language
- Include code examples where helpful
- Keep documentation up-to-date with code changes
- Use proper markdown formatting

## 🔧 Development Setup

### Prerequisites

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) package manager
- Git

### Setup

```bash
# Clone your fork
git clone https://github.com/your-username/hello-arpit-mcp.git
cd hello-arpit-mcp

# Create virtual environment
uv venv
source .venv/bin/activate

# Install dependencies
uv sync

# Install development dependencies
uv add --dev pytest black flake8 mypy
```

### Code Formatting

```bash
# Format code
black arpit_mcp_server.py

# Lint code
flake8 arpit_mcp_server.py

# Type checking
mypy arpit_mcp_server.py
```

## 🚀 Release Process

### Version Bumping

- **Patch** (1.0.1): Bug fixes, minor improvements
- **Minor** (1.1.0): New features, backward compatible
- **Major** (2.0.0): Breaking changes

### Release Checklist

- [ ] Update version in `pyproject.toml`
- [ ] Update `README.md` if needed
- [ ] Run all tests
- [ ] Update `CHANGELOG.md`
- [ ] Create release tag
- [ ] Test installation process

## 📝 Commit Message Format

Use clear, descriptive commit messages:

```
Add: new tool for filtering skills by category
Fix: handle missing JSON file gracefully
Update: improve error messages
Docs: add examples for Claude Desktop integration
```

### Commit Types

- **Add**: New features
- **Fix**: Bug fixes
- **Update**: Improvements to existing features
- **Remove**: Remove features or code
- **Docs**: Documentation changes
- **Test**: Test-related changes
- **Refactor**: Code refactoring
- **Style**: Code style changes

## 🐛 Bug Reports

When reporting bugs, please include:

1. **Environment**:
   - OS and version
   - Python version
   - FastMCP version
   - Claude Desktop version (if applicable)

2. **Steps to Reproduce**:
   - Clear, numbered steps
   - Expected behavior
   - Actual behavior

3. **Additional Context**:
   - Error messages
   - Screenshots (if applicable)
   - Log files

## 💡 Feature Requests

When requesting features:

1. **Describe the feature** clearly
2. **Explain the use case** and benefits
3. **Provide examples** of how it would work
4. **Consider implementation** complexity

## 📞 Getting Help

- **Issues**: Use GitHub Issues for bugs and feature requests
- **Discussions**: Use GitHub Discussions for questions and ideas
- **Email**: Contact Arpit Tiwari at arpitbittu143@gmail.com

## 📄 License

By contributing to this project, you agree that your contributions will be licensed under the MIT License.

## 🙏 Recognition

Contributors will be recognized in:
- `README.md` contributors section
- Release notes
- Project documentation

Thank you for contributing to Hello Arpit MCP! 🎉
