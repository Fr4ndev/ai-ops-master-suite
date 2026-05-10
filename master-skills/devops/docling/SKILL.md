---
name: docling
description: "Document processing stack: PDF/DOC parsing, OCR, image extraction, Markdown conversion. Exposed via Sema4.ai Action Server as MCP tools for AI agents. Use for: processing documents from URLs or local paths, extracting text and images from PDFs, converting documents to clean Markdown for LLM ingestion."
---

# Docling - Document Processing for AI Agents

Production-grade document processing stack that exposes PDF/DOC parsing as MCP tools via Sema4.ai Action Server. Two coordinated services handle OCR, parsing, image extraction, and Markdown conversion using Docling + EasyOCR.

## Architecture

```
Agent → MCP/OpenAPI → docling-tools (:8082) → HTTP → docling-service (:8085) → [Docling + EasyOCR]
```

- **docling-service** (port 8085): FastAPI ML microservice handling the heavy lifting (OCR, parsing)
- **docling-tools** (port 8082): Sema4.ai Action Server exposing thin HTTP wrappers as MCP tools

## Available Actions (MCP Tools)

### 1. `parse_document`
Full document parse with OCR + image extraction.
```json
{
  "source": "/path/to/file.pdf",
  "output_format": "markdown",
  "save_images": true,
  "public_base_url": ""
}
```
Returns: `{status, content, page_count, images, image_count}`

### 2. `extract_and_save_images`
Image-only extraction from documents.
```json
{
  "source": "https://example.com/document.pdf",
  "output_subdir": "docling",
  "public_base_url": ""
}
```
Returns: `{status, source, image_count, images}`

### 3. `convert_to_markdown`
Fast text-only conversion to Markdown (no OCR).
```json
{
  "source": "/path/to/file.pdf",
  "save_images": false,
  "public_base_url": ""
}
```
Returns: `{status, markdown, images, char_count, image_count}`

## Installation

### 1. docling-service (ML backend)

```bash
cd ~/docling-service
python3 -m venv .venv
.venv/bin/pip install --upgrade pip
.venv/bin/pip install fastapi uvicorn docling==2.14.0 httpx Pillow python-multipart easyocr
```

### 2. docling-tools (Action Server)

```bash
cd ~/ai-research/docling-tools
action-server start --port 8082
```

conda.yaml:
```yaml
channels:
  - conda-forge
dependencies:
  - python=3.12
  - pip=24.*
  - pip:
      - sema4ai-actions>=1.0.0
      - httpx>=0.27.0
```

## Startup Order

```bash
# Terminal 1: Start ML backend first
cd ~/docling-service && ./start.sh

# Terminal 2: Then Action Server
cd ~/ai-research/docling-tools && action-server start --port 8082

# For public exposure with HTTPS tunnel:
action-server start --port 8082 --expose
```

## MCP Integration

```json
{
  "mcpServers": {
    "docling-tools": {
      "url": "http://localhost:8082/mcp"
    }
  }
}
```

With --expose:
```json
{
  "mcpServers": {
    "docling-tools": {
      "url": "https://a1b2c3d4.sema4ai.link/api/mcp/"
    }
  }
}
```

## Health Checks

```bash
# Verify docling-service is running
curl -s http://localhost:8085/health
# Expected: {"status": "ok", "easyocr": true}

# Verify Action Server
curl -s http://localhost:8082/openapi.json | grep "parse_document"
```

## Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `DOCLING_SERVICE_URL` | `http://localhost:8085` | Backend service URL |
| `DOCLING_IMAGES_DIR` | `/home/franjr/ai-research/public/images/docling` | Image storage |

## Endpoints

| Service | Method | Route | Description |
|---------|--------|-------|-------------|
| docling-service | GET | `/health` | Service status |
| docling-service | POST | `/parse` | Full parse |
| docling-service | POST | `/extract-images` | Image extraction |
| docling-service | POST | `/to-markdown` | Markdown conversion |
| docling-service | GET | `/openapi.json` | OpenAPI spec |
| Action Server | - | `/mcp` | MCP endpoint |
| Action Server | - | `/openapi.json` | Actions spec |
| Action Server | - | `/` | Web UI |

## Common Failure Modes

- "Connection refused" on 8085 → docling-service not running: `cd ~/docling-service && ./start.sh`
- "Connection refused" on 8082 → Action Server not running: `cd ~/docling-tools && action-server start --port 8082`
- EasyOCR models not found → first run auto-downloads ~50MB, wait for completion
- Timeout on large PDFs → read timeout is 600s, retry if needed

## Agent Use Cases

1. "Process this PDF research paper" → `parse_document` with OCR
2. "Extract all images from this document" → `extract_and_save_images`
3. "Convert this PDF to Markdown for me" → `convert_to_markdown`
4. "Build a knowledge graph from these papers" → Docling → Markdown → graphify

## Combined Pipeline (with graphify)

```
PDF Document
    │
    ▼ docling (parse_document / convert_to_markdown)
Markdown text
    │
    ▼ graphify (/graphify on output dir)
Knowledge Graph (HTML + JSON + report)
    │
    ▼ graphify --neo4j-push
Neo4j queryable graph
```
