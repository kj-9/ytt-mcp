# ytt-mcp

[![PyPI](https://img.shields.io/pypi/v/ytt-mcp.svg)](https://pypi.org/project/ytt-mcp/)
[![Changelog](https://img.shields.io/github/v/release/kj-9/ytt-mcp?include_prereleases&label=changelog)](https://github.com/kj-9/ytt-mcp/releases)
[![Tests](https://github.com/kj-9/ytt-mcp/actions/workflows/ci.yml/badge.svg)](https://github.com/kj-9/ytt-mcp/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](https://github.com/kj-9/ytt-mcp/blob/master/LICENSE)

youtube transcription mcp server

## Installation

For gemini-cli:

```sh
❯ uvx fastmcp install gemini-cli ytt_mcp/server.py
```

## Usage

## Development

To contribute to this tool, first checkout the code. Then create a new virtual environment using uv:
```bash
make sync
```

To run the tests:
```bash
make test
```

To run all formatting and linting, type check:
```bash
make check
```

this also runs [cog](https://cog.readthedocs.io/en/latest/) on README.md and updates the help message inside it.
