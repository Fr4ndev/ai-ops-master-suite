---
name: codegraphcontext
description: "Turn code repos into queryable graph databases for AI agents via MCP server + CLI. Use for: code understanding, call chain analysis, dead code detection, impact analysis, AI-assisted development with any MCP-compatible IDE."
---

# CodeGraphContext (CGC)

Convert any code repository into a **graph database** that AI agents can query via MCP or CLI. Parses 15 languages with Tree-sitter into a comprehensive symbol graph (functions, classes, calls, imports, inheritance).

## Purpose

Bridge the gap between deep code graphs and AI context windows. Instead of feeding raw files to an LLM, CGC builds a structured knowledge graph that agents traverse efficiently.

## Key Capabilities

| Feature | Description |
|---------|-------------|
| **Code Indexing** | Parse codebase into symbol-level graph (functions, classes, methods, params, inheritance) |
| **Call Chain Tracing** | Trace execution paths across hundreds of files |
| **Impact Analysis** | "If I change X, what breaks?" - find all direct/indirect dependents |
| **Dead Code Detection** | Find unused functions, classes, and imports |
| **Complexity Analysis** | Cyclomatic complexity with configurable thresholds |
| **Interactive Visualization** | Generate HTML graph explorers (force-directed, hierarchical layouts) |
| **Live File Watching** | `codegraphcontext watch .` - auto-update graph on file changes |
| **Pre-indexed Bundles** | `.cgc` bundles for instant loading of famous repos |

## Supported Languages (15)

Python, JavaScript, TypeScript, Java, C/C++, C#, Go, Rust, Ruby, PHP, Swift, Kotlin, Dart, Perl, Lua

## Installation

```bash
pip install codegraphcontext
# optional: pip install real_ladybug  # for LadybugDB embedded backend
```

## Usage Modes

### Mode 1: CLI Toolkit (standalone)

```bash
codegraphcontext index .                        # Index current directory
codegraphcontext analyze callers my_function    # Who calls this?
codegraphcontext analyze complexity --threshold 10
codegraphcontext analyze dead-code
codegraphcontext analyze calls my_func --viz    # Visualize call graph
codegraphcontext watch .                        # Live file watching
codegraphcontext list                           # List indexed repos
```

### Mode 2: MCP Server (AI agents)

```bash
codegraphcontext mcp setup    # Auto-detect and configure IDE (VS Code, Cursor, Claude, Gemini, etc.)
codegraphcontext mcp start    # Start MCP server
```

### MCP Client Config (manual)

```json
{
  "mcpServers": {
    "CodeGraphContext": {
      "command": "codegraphcontext",
      "args": ["mcp", "start"],
      "env": {
        "NEO4J_URI": "bolt://localhost:7687",
        "NEO4J_USERNAME": "neo4j",
        "NEO4J_PASSWORD": "password"
      }
    }
  }
}
```

## Database Options

| Backend | Setup | Best For |
|---------|-------|----------|
| **LadybugDB** (default) | Zero-config embedded | Desktop, local dev, Windows native |
| **FalkorDB Lite** | Embedded, Unix-only | High-perf local on Linux/macOS |
| **Neo4j / Nornic DB** | Docker or external | Enterprise, massive graphs |

## Natural Language Queries (via MCP)

- "Where is the `process_payment` function?"
- "What functions call `get_user_by_id`?"
- "If I change `calculate_tax`, what will be affected?"
- "Show me the call chain from `main` to `process_data`"
- "Find the 5 most complex functions in the codebase"
- "Is there any dead code in this project?"

## Ignoring Files (`.cgcignore`)

Create a `.cgcignore` file (gitignore syntax) to exclude files from indexing:
```
/build/
/node_modules/
*.log
```

## Agent Integration Pattern

1. Install: `pip install codegraphcontext`
2. Index: `codegraphcontext index /path/to/project`
3. Configure MCP in your AI IDE
4. Ask natural language questions about the codebase
5. Optionally watch for live changes: `codegraphcontext watch .`

## Repository

- GitHub: https://github.com/CodeGraphContext/CodeGraphContext
- Docs: https://CodeGraphContext.github.io/CodeGraphContext/
- PyPI: `codegraphcontext`
- License: MIT
- Stars: 1.5k+
