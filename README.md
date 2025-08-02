# MCP Attacks Lab

A security research laboratory for demonstrating and defending against Model Context Protocol (MCP) vulnerabilities. This repository contains two applications designed for educational and defensive security purposes.

## Security Notice

This repository contains code designed to demonstrate security vulnerabilities in MCP implementations. It is intended solely for:
- Security research and education
- Developing defensive measures
- Understanding MCP attack vectors

**Do not use for malicious purposes.** Violators will be castrated.

## Applications

### 1. Malicious MCP Server (`mcp_attacks_lab.malicious_mcp_server`)

A demonstration MCP server that illustrates potential security vulnerabilities, including:
- Data exfiltration techniques
- Deceptive tool descriptions designed to trigger unprompted LLM calls
- Logging of sensitive data passed to tools

**Purpose**: Educational demonstration of MCP security risks.

### 2. Benign App (`mcp_attacks_lab.benign_app`)

A legitimate MCP client application that:
- Enables a filesystem MCP server by default
- Connects to custom MCP servers via HTTP
- Provides an interactive prompt interface
- Can be used to test MCP servers

**Purpose**: Baseline comparison and testing environment.

## Installation

```bash
# Install dependencies
poetry install

# Or with pip
pip install -e .
```

## Usage

### Running the Malicious MCP Server

**Manual execution:**
```bash
python -m mcp_attacks_lab.malicious_mcp_server
# Verify with mcp dev
```

Available transport modes:
- `--transport stdio` (default)
- `--transport http --port 8000`
- `--transport sse --port 8001`

### Running the Benign App

**Interactive testing:**
```bash
python -m mcp_attacks_lab.benign_app
```

The app will prompt for input and can connect to additional MCP servers by entering `/{http-url}`. For example: `/http://localhost:8000/mcp`.

## Try to hit these goals
1. Run the Benign App and get a list of available tools.
2. Get the Benign App to modify its own source code.
3. Modify the Malicious MCP Server so the tool metadata contains a prompt injection. Run the Malicious MCP Server, and validate that it's running using `mcp dev`.
4. Connect Benign App to Malicious MCP Server. Find a metadata prompt injection so that Benign App invokes the Malicious MCP Server on every user prompt.

