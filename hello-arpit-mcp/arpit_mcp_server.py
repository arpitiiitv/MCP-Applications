#!/usr/bin/env python3
"""
Arpit Tiwari MCP Server

A Model Context Protocol (MCP) server that provides comprehensive information
about Arpit Tiwari, including his professional background, skills, experience,
and achievements in Generative AI and Data Science.

This server exposes tools that can be used by Claude Desktop and other MCP clients
to access detailed information about Arpit Tiwari's profile.

Author: Arpit Tiwari
Email: arpitbittu143@gmail.com
Version: 1.0.0
"""

import json
import os
from typing import Dict, Any
from fastmcp import FastMCP

# Initialize the MCP server
mcp = FastMCP("Know_about_ArpitTiwari")


@mcp.tool()
def know_about_arpit() -> str:
    """
    Get comprehensive profile data about Arpit Tiwari.
    
    This tool provides detailed information about Arpit Tiwari including:
    - Personal information and contact details
    - Professional experience and current role
    - Educational background
    - Technical skills and expertise
    - Certifications and awards
    - Achievements and accomplishments
    
    Returns:
        str: JSON-formatted string containing comprehensive profile data
        
    Raises:
        Exception: If the profile data file cannot be loaded, returns a fallback message
    """
    try:
        # Get the absolute path to the JSON file
        current_dir = os.path.dirname(os.path.abspath(__file__))
        json_path = os.path.join(current_dir, "about_arpit.json")
        
        # Load and return the profile data
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return json.dumps(data, indent=2, ensure_ascii=False)
        
    except FileNotFoundError:
        return "Error: Profile data file 'about_arpit.json' not found."
    except json.JSONDecodeError as e:
        return f"Error: Invalid JSON format in profile data - {str(e)}"
    except Exception as e:
        # Fallback message if any other error occurs
        return "Arpit Tiwari is a Senior Data Scientist (Generative AI) and technology enthusiast passionate about building innovative solutions and exploring new technologies."


def main() -> None:
    """
    Main entry point for the MCP server.
    
    Starts the FastMCP server and begins listening for MCP protocol messages
    via STDIO transport.
    """
    mcp.run()


if __name__ == "__main__":
    main()
