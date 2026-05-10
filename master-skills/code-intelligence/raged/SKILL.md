---
name: raged
description: "AST-RAG: Code intelligence with Tree-sitter AST parsing + Neo4j graph + Qdrant vector embeddings. Use for: semantic code search, definition lookup, call graph analysis, signature search, codebase navigation. Python-native with MCP server."
---

# AST-RAG (raged)

Context-aware code intelligence system combining **AST parsing** (Tree-sitter), **graph database** (Neo4j), and **vector embeddings** (Qdrant with bge-m3). Python-native, CLI-first, with MCP server for AI agent integration.

## Purpose

Parse code into AST nodes, build a graph of symbols and relationships in Neo4j, and index semantic embeddings in Qdrant for hybrid structural+semantic queries. Ideal for codebase understanding and navigation by both developers and AI agents.

## Architecture

```
Input Codebase
    │
    ▼
ParserManager (Tree-sitter)
    │
    ├──► Neo4j (graph: symbols, calls, inheritance)
    └──► Qdrant (vectors: semantic embeddings via bge-m3)
    │
    ▼
ASTRagAPI (query layer)
    │
    ├──► CLI (Typer)
    └──► MCP Server
```

## Key Capabilities

| Feature | Description | Example |
|---------|-------------|---------|
| **Semantic Search** | Natural language code search | `ast-rag query "batch upsert nodes"` |
| **Definition Lookup** | Jump to class/function by name | `ast-rag goto EmbeddingManager` |
| **Call Graph** | Find callers/callees at depth | `ast-rag callers build_embeddings --depth 2` |
| **Find References** | All symbol usages | `ast-rag refs UserService` |
| **Signature Search** | Search by function pattern | `ast-rag sig "process(int, String)"` |
| **Quality Evaluation** | Precision/recall metrics | `ast-rag evaluate --all` |
| **Incremental Indexing** | Git-based + filesystem watcher | `ast-rag update <path>` |

## Supported Languages

| Language | Depth | Features |
|----------|-------|----------|
| Java | Full | Classes, interfaces, methods, DI, inheritance, overrides |
| C++ | Full | Classes, templates, virtual calls, lambdas |
| Rust | Full | Structs, traits, impls, generics, macros |
| Python | Good | Classes, functions, imports, type hints |
| TypeScript | Good | Classes, interfaces, functions, imports |

## Quality Metrics

| Metric | Target | Actual |
|--------|--------|--------|
| Pass Rate | >80% | 100% |
| F1 Score | >0.85 | 0.98 |
| Precision | >0.85 | 0.98 |
| Recall | >0.85 | 0.97 |

## Installation

```bash
git clone https://github.com/lexasub/raged && cd raged
python -m venv venv && source venv/bin/activate
pip install -e .

# Start databases (Docker)
docker run -d --name neo4j -p 7687:7687 -p 7474:7474 neo4j:latest
docker run -d --name qdrant -p 6333:6333 qdrant/qdrant:latest
```

## CLI Commands

```bash
ast-rag init <path>              # Full indexing
ast-rag update <path>            # Incremental update from git diff
ast-rag query "<text>"           # Semantic search
ast-rag goto <name>              # Find definition
ast-rag callers <name> --depth N # Find callers
ast-rag refs <name>              # Find all references
ast-rag sig <pattern>            # Signature search
ast-rag evaluate --all           # Quality evaluation
ast-rag workspace <path>         # Show workspace changes
```

## Agent Integration Pattern

1. Start Neo4j + Qdrant via Docker
2. Install raged: `pip install -e .`
3. Index codebase: `ast-rag init /path/to/project`
4. Use CLI directly or configure MCP for AI agents
5. Update incrementally: `ast-rag update /path/to/project`

## Roadmap

- IDE Integration (MCP, skills, CLI for OpenCode, Kilocode, Claude Code, Cursor) - In Progress
- Rust rewrite for performance
- Multi-project/monorepo support
- Alternative vector stores (Chroma, etc.)

## Repository

- GitHub: https://github.com/lexasub/raged
- License: LGPL v3
- Tech: Python, Tree-sitter, Neo4j, Qdrant, bge-m3, Typer
