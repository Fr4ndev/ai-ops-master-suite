---
name: graph-rag-indexer
description: "Comparative framework: Vector-only RAG vs GraphRAG for code retrieval. Use for: understanding when GraphRAG outperforms vector search, benchmarking code retrieval strategies, learning hybrid vector+graph traversal patterns."
---

# Graph RAG Indexer (grag-indexer)

Educational and benchmarking framework comparing **Traditional RAG** (vector-only) against **GraphRAG** (vector + graph traversal) for code snippet retrieval. Built with Tree-sitter, Neo4j, Milvus, and OpenAI embeddings.

## Purpose

Demonstrate and measure why structural code graphs improve retrieval quality over pure semantic search. Useful for understanding the trade-offs and choosing the right approach for your codebase.

## Architecture

```
JavaScript files
    │
    ▼
Tree-sitter Parser (AST)
    │
    ├──► Milvus (embeddings via OpenAI)
    └──► Neo4j (graph: CodeFile, Function, Module, Variable nodes + CONTAINS, CALLS, REQUIRES edges)
    │
    ▼
Query: Vector-only vs GraphRAG comparison
```

## Key Insight: Vector vs GraphRAG

| Approach | Method | Strength | Weakness |
|----------|--------|----------|----------|
| **Traditional RAG** | Vector similarity search only | Good semantic matching | Misses structural relationships |
| **GraphRAG** | Vector search + graph traversal | Structural + semantic context | More setup complexity |

GraphRAG workflow:
1. Vector search finds initial candidate functions
2. Graph traversal follows `CALLS`, `CONTAINS`, shared `REQUIRES` edges
3. Results are combined and deduplicated

## Tech Stack

- Python 3.10+
- Tree-sitter (JavaScript parsing)
- Neo4j (graph database)
- Milvus (vector database)
- OpenAI (embeddings)
- Docker Compose

## When to Use This Pattern

- **You have a codebase > 10k LOC** where structural relationships matter
- **You're building a Code RAG system** and need to decide vector-only vs hybrid
- **You're researching retrieval quality** for code-specific queries
- **You want to understand** why GraphRAG wins on structural queries (call chains, dependencies)

## Setup

```bash
git clone https://github.com/dead8309/graph-rag-indexer && cd grag-indexer
uv sync
cp .env.example .env
# Add your OpenAI API key
docker compose up -d  # Start Milvus + Neo4j
uv run python -m src.main
```

## Exploring the Graph

Open Neo4j Browser at `http://localhost:7474`, connect with `bolt://localhost:7687`, and run Cypher queries against the code graph.

## Repository

- GitHub: https://github.com/dead8309/graph-rag-indexer
- License: MIT
- Tech: Python, Tree-sitter, Neo4j, Milvus, OpenAI, LangChain
