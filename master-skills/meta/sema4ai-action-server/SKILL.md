---
name: sema4ai-action-server
description: "Complete reference for Sema4.ai Action Server: architecture, @action patterns, conda environments, MCP integration, --expose tunnels, static file serving, LangChain connection, and production deployment. Use when building any tool that needs MCP exposure via Action Server."
---

# Sema4.ai Action Server - Complete Reference

The definitive guide to exposing Python functions as MCP tools for AI agents. Every `@action` becomes both a REST endpoint and an MCP tool automatically.

## Quick Start

```bash
action-server start --auto-reload --expose --dir ./my-package
```

## Core Concepts

| Concept | Description |
|---------|-------------|
| **Action Package** | Folder with `package.yaml` + `conda.yaml` + `actions/*.py` |
| **@action** | Decorator that registers a Python function as an agent tool |
| **package.yaml** | Manifest (spec-version: v2): name, version, deps |
| **conda.yaml** | Conda env spec; Action Server creates isolated envs automatically |
| **MCP endpoint** | `/api/mcp/` - connects LLM agents (Claude, Gemini, LangChain) |
| **--expose** | Creates public `*.sema4ai.link` HTTPS tunnel for testing |
| **is_consequential** | Marks actions with side effects (file writes, emails) |

## Package Structure

```
my-action-package/
├── package.yaml          # REQUIRED: manifest
├── conda.yaml            # REQUIRED: Python environment
├── actions/
│   ├── my_actions.py     # @action functions
│   └── helpers.py        # internal (not exposed)
├── public/               # optional: static assets
│   └── images/
└── README.md
```

## Writing @action Functions

### Minimal

```python
from sema4ai.actions import action

@action
def greet(name: str) -> str:
    """Return a greeting.

    Args:
        name: The person to greet.

    Returns:
        Greeting string.
    """
    return f"Hello, {name}!"
```

### With side effects

```python
@action(is_consequential=True)
def write_report(content: str, path: str) -> str:
    """Write a report to disk."""
    with open(path, 'w') as f:
        f.write(content)
    return f"Report written to {path}"
```

### Docstring format (Google style)

```python
@action
def parse_pdf(source: str, output_format: str = "markdown") -> str:
    """Parse a PDF and return structured content.

    Args:
        source: HTTP/HTTPS URL or absolute local path to the PDF.
        output_format: Output format. Options: "markdown", "json".

    Returns:
        JSON string with keys: status, content, page_count.

    Examples:
        >>> result = parse_pdf("https://example.com/report.pdf")
        >>> data = json.loads(result)
    """
```

**The docstring becomes the MCP tool description seen by the LLM.** Write it as if explaining the tool to the model.

## Type Support

| Python type | JSON schema | Notes |
|-------------|-------------|-------|
| `str` | `string` | Most common for agent I/O |
| `int`, `float` | `number` | |
| `bool` | `boolean` | |
| `list[str]` | `array` | |
| Pydantic `BaseModel` | `object` | Full validation |

**Best practice**: always return `str` (JSON string). Agents handle string I/O most reliably.

## Static File Serving

```python
from sema4ai.actions import get_app
from fastapi.staticfiles import StaticFiles
from pathlib import Path

PUBLIC_DIR = Path(__file__).parent.parent / "public" / "images"
PUBLIC_DIR.mkdir(parents=True, exist_ok=True)

app = get_app()
app.mount("/public/images", StaticFiles(directory=str(PUBLIC_DIR)), name="static_images")
```

Then return URLs from actions:
```python
base = os.environ.get("ACTION_SERVER_URL", "http://localhost:8080")
url = f"{base}/public/images/{filename}"
```

## package.yaml

```yaml
spec-version: v2          # REQUIRED

name: my-package           # REQUIRED: kebab-case
description: >
  What this package does.

version: 1.0.0
documentation: README.md

dependencies:
  conda: conda.yaml

actions:
  - actions/my_actions.py
  - actions/other.py
```

## conda.yaml

```yaml
channels:
  - conda-forge

dependencies:
  - python=3.12
  - pip
  - pip:
    - sema4ai-actions>=0.10.0
    - httpx>=0.27.0
```

## CLI Commands

```bash
action-server start                           # Start in current dir
action-server start --port 8082               # Custom port
action-server start --auto-reload             # Hot reload on changes
action-server start --expose                  # Public HTTPS tunnel
action-server start --dir /path/to/package    # Specific package dir
action-server schema                          # List discovered actions
action-server version                         # Check version
```

## --expose: Rapid Testing

Creates a public `*.sema4ai.link` HTTPS tunnel:

```bash
action-server start --auto-reload --expose
# Output:
# ✓ Public URL: https://a1b2c3d4.sema4ai.link
# ✓ MCP endpoint: https://a1b2c3d4.sema4ai.link/api/mcp/
```

Then connect any MCP client:
```json
{
  "mcpServers": {
    "my-tools": {
      "url": "https://a1b2c3d4.sema4ai.link/api/mcp/"
    }
  }
}
```

## MCP Integration Patterns

### LangChain

```python
from langchain_mcp_adapters.client import MultiServerMCPClient

async with MultiServerMCPClient({
    "my-package": {
        "url": "https://a1b2c3d4.sema4ai.link/api/mcp/",
        "transport": "streamable_http",
    }
}) as client:
    tools = client.get_tools()
```

### Multiple packages

```python
async with MultiServerMCPClient({
    "docling-tools": {"url": "http://localhost:8082/api/mcp/", "transport": "streamable_http"},
    "other-tools":  {"url": "http://localhost:8083/api/mcp/", "transport": "streamable_http"},
}) as client:
    all_tools = client.get_tools()
```

### Direct REST call

```bash
curl -X POST http://localhost:8082/api/actions/my-package/my-action/run \
  -H "Content-Type: application/json" \
  -d '{"param1": "value"}'
```

URL pattern: `/api/actions/<package-name>/<action-name-kebab>/run`

## Production Deployment

```bash
# No --expose in production. Use nginx/Caddy for TLS.
action-server start --port 8082 --dir /opt/action-packages/my-package

# systemd unit
[Service]
ExecStart=action-server start --port 8082 --dir /opt/action-packages/my-package
Restart=always
```

Multiple packages: different ports (8081, 8082, 8083...) routed via nginx path prefixes.

## Debugging

```bash
# Action not found?
action-server schema --dir ./my-package

# Conda env not rebuilding?
find ~/.sema4ai -name "*.lock" -delete

# Verbose logs
action-server start --auto-reload --expose 2>&1 | tee action-server.log
```

## Combined Pattern: Any Tool → MCP

The universal recipe for exposing any Python tool as MCP:
1. Write the core logic (FastAPI, ML model, CLI tool, etc.)
2. Create a Sema4.ai action package with thin `@action` wrappers
3. Start Action Server with `--expose` for testing
4. Connect via MCP URL to Claude, Cursor, Gemini, LangChain

This is how docling-tools, graphify, and any other tool becomes agent-accessible.
