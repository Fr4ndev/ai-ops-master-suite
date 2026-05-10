---
name: code-graph-rag-mcp
description: "High-performance multi-language code analysis with semantic intelligence via MCP. Use for: semantic code search, impact analysis, clone detection, refactoring suggestions, hotspot analysis across 11 languages. 5.5x faster than native Claude tools."
---

# Code Graph RAG MCP Server (er77)

Advanced multi-language code analysis MCP server with **26 MCP methods**, semantic search, and multi-agent coordination. Parses 11 languages with Tree-sitter, indexes into SQLite + vector store for hybrid structural+semantic queries.

## Purpose

Provide agents with the fastest, most comprehensive code analysis possible. Combines AST-level structural parsing with semantic embeddings for deep code understanding.

## Key Capabilities (26 MCP Methods)

| Category | Method | Description |
|----------|--------|-------------|
| **Indexing** | `index`, `clean_index`, `batch_index` | Full/re-index with progress tracking, resumable for large repos |
| **Search** | `semantic_search`, `search_entities` | Natural language code search + structural entity lookup |
| **Analysis** | `analyze_impact`, `analyze_hotspots` | Change impact prediction, complexity/coupling metrics |
| **Graph** | `get_graph`, `list_entity_relationships` | Full graph export, relationship traversal |
| **Clones** | `detect_code_clones`, `jscpd_detect_clones` | Semantic + JSCPD-based duplicate detection |
| **Refactoring** | `suggest_refactoring` | AI-powered code improvement suggestions |
| **Health** | `get_graph_health`, `reset_graph` | Database diagnostics, safe reset |
| **Telemetry** | `get_agent_metrics`, `get_bus_stats`, `clear_bus_topic` | Runtime metrics, knowledge bus diagnostics |

## Supported Languages (11)

Python, TypeScript, JavaScript, C/C++, C#, Rust, Go, Java, Kotlin, VBA

## Performance

| Metric | Value |
|--------|-------|
| Parsing Speed | 100+ files/second |
| Query Response | <100ms (vector + graph) |
| Memory Usage | 65MB baseline |
| vs Native Claude | 5.5x faster execution |

## Installation

```bash
npm install -g @er77/code-graph-rag-mcp
# or from GitHub releases
```

## MCP Integration

### Claude Desktop

```bash
npx @modelcontextprotocol/inspector add code-graph-rag \
  --command "npx" \
  --args "@er77/code-graph-rag-mcp /path/to/your/codebase"
```

### Claude Code

```bash
claude mcp add code-graph-rag -s user \
  -e MCP_EMBEDDING_PROVIDER=openai \
  -e MCP_EMBEDDING_MODEL=gemini-embedding-001 \
  -e MCP_EMBEDDING_ENABLED=true \
  -e OPENAI_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai \
  -e OPENAI_API_KEY=YOUR_KEY \
  -e MCP_SEMANTIC_WARMUP_LIMIT=0 \
  -- code-graph-rag-mcp /path/to/your/codebase
```

### Codex CLI

```bash
codex mcp add code-graph-rag -- code-graph-rag-mcp
```

### Manual Config

```json
{
  "mcpServers": {
    "code-graph-rag": {
      "command": "npx",
      "args": ["@er77/code-graph-rag-mcp", "/path/to/codebase"],
      "env": { "MCP_TIMEOUT": "80000" }
    }
  }
}
```

## Agent Queries

- "What entities are in my codebase?"
- "Find similar code to this function"
- "Analyze the impact of changing this class"
- "Suggest refactoring for this file"
- "Find authentication functions" (semantic search)
- "Detect duplicate code patterns"

## Multi-Project Support

Run multiple instances pointing to different codebases. Use `batch_index` with `maxFilesPerBatch` for large repos. Per-repo isolation via `.code-graph-rag/vectors.db`.

## Troubleshooting

- **Claude Code timeout**: Set `MCP_SEMANTIC_WARMUP_LIMIT=0` to skip cache warmup
- **Large repos**: Use `batch_index` with small `maxFilesPerBatch`, keep calling with `sessionId` until `done:true`
- **DB migration**: Delete `./.code-graph-rag/vectors.db` and re-index if schema errors

## Repository

- GitHub: https://github.com/er77/code-graph-rag-mcp
- NPM: `@er77/code-graph-rag-mcp`
- License: MIT
- Version: 2.7.x+
