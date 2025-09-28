### Project Overview

This is a Python project that provides a command-line tool and a `fastmcp` server for fetching YouTube video transcripts. The core logic uses the `yt-dlp` library to download subtitles in TTML format and then parses them to extract the text.

### Building and Running

*   **Installation:** `pip install ytt-mcp`
*   **Running the CLI:** `ytt-mcp --help` or `python -m ytt_mcp --help`
*   **Development Setup:** `make sync`
*   **Running Tests:** `make test`
*   **Running Checks (linting, formatting, type checking):** `make check`

### Development Conventions

*   The project uses `ruff` for linting and formatting.
*   Type checking is done with `ty`.
*   Tests are written with `pytest`.

### FastMCP Server

This project includes a `fastmcp` server. FastMCP is a Pythonic framework for building and deploying Multi-Capability Protocol (MCP) servers and clients, offering features for authentication, logging, message handling, and integrations with various LLM APIs. For more details, refer to the official documentation: https://gofastmcp.com/llms.txt