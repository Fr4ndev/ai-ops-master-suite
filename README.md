# AI Ops Master Skills

Universal skills for AI developers working across projects. **26 skills** across 6 categories. Project-agnostic, agent-accessible.

## Estructura

```
ai_ops_master_skills/
├── README.md + skill-registry.json (26 skills)
│
├── fundamentals/          (7)  Skills universales base
├── enhanced/              (2/7) Enhanced editions WIP
├── master-skills/
│   ├── _template/         Plantilla + estándares
│   ├── meta/              (8)  Meta-cognitivas + pipelines
│   ├── devops/            (6)  Cloud, deployment, doc processing
│   ├── code-intelligence/ (4)  Code graph, RAG, AST tools
│   └── github-master/     (1)  GitHub automation
└── research/              Documentación de investigación
```

## Skills Directory

### 🧱 Fundamentals (7)
| # | Skill | Propósito |
|---|-------|-----------|
| 01 | Git Operations | Stage, commit, push, branch management |
| 02 | Terminal Mastery | Linux/bash, archivos, procesos, red |
| 03 | Code Quality | Code review, linting, seguridad, refactoring |
| 04 | Deployment | Servicios, Docker, env vars, producción |
| 05 | Agentic Setup | AGENTS.md, scaffolding, skills injection |
| 06 | Debugger | Protocolo de debugging en 6 pasos [+enhanced] |
| 07 | Web Search | Investigación, documentación, validation [+enhanced] |

### 🧠 Meta Skills (8)
| Skill | Función |
|-------|---------|
| Skill Creator Pro | Crear nuevas skills estandarizadas |
| Autonomous PR Agent | Automatización de PR lifecycle |
| Repo Health Auditor | Escaneo de buenas prácticas |
| Project Brain | Coordinación multi-agente |
| Skill Discovery | Catálogo dinámico de skills |
| **Graphify** | Knowledge graph universal (code, docs, PDFs, imágenes, video) |
| **Sema4.ai Action Server** | Exponer cualquier tool Python como MCP |
| **Code Graph Pipeline** | **Combo meta**: graphify + CodeGraphContext + Ollama + Qdrant |

### 🛠️ DevOps & Cloud (6)
| Skill | Propósito |
|-------|-----------|
| Terraform Master | IaC orquestación profesional |
| Self-Healing Agent | Auto-remediación autónoma |
| Cloud Cost Optimizer | Reducción de costes cloud |
| Security Scanner | Detección proactiva de vulnerabilidades |
| GH Actions Orchestrator | CI/CD pipeline management |
| **Docling** | PDF/DOC → Markdown via OCR + MCP |

### 🔬 Code Intelligence (4)
| Skill | Stack | Para qué |
|-------|-------|----------|
| **CodeGraphContext** | Tree-sitter, Neo4j/LadybugDB, Python | Code → Graph para agentes (15 langs) |
| **Code Graph RAG MCP** | Tree-sitter, SQLite+Vec, Node.js | 26 métodos MCP, 5.5x más rápido (11 langs) |
| **AST-RAG (raged)** | Tree-sitter, Neo4j, Qdrant, bge-m3 | Python-native code intelligence |
| **Graph RAG Indexer** | Tree-sitter, Neo4j, Milvus, OpenAI | Benchmark: Vector vs GraphRAG |

### 🔧 Especializadas (1)
| Skill | Propósito |
|-------|-----------|
| GitHub Master | Automatización avanzada de GitHub |

## Pipeline de ataque a codebase (Titán mode)

```
code-graph-pipeline (meta-skill)
    │
    ├── 1. graphify → Knowledge graph (comunidades, conexiones sorprendentes)
    ├── 2. CodeGraphContext → Symbol graph (call chains, dead code, complejidad)
    ├── 3. Ollama + Qdrant → Embeddings locales (búsqueda semántica)
    └── 4. MCP Gateway → Todo accesible para agentes AI
```

Ver `master-skills/meta/code-graph-pipeline/SKILL.md` para el pipeline completo.

## Tendencias 2026 adoptadas

- **MCP Servers**: graphify, CodeGraphContext, Docling, code-graph-rag-mcp exponen MCP
- **Symbol-level Graph**: Tree-sitter a nivel de símbolos, no chunks de texto
- **Híbrido Vector + Graph**: Semantic search + structural traversal
- **Action Server**: Sema4.ai para exponer cualquier Python tool como MCP en minutos

## Cómo Usar

1. **Project-specific AGENTS.md** → Primero siempre
2. **Master skills** → Referenciar según necesidad
3. **Code Graph Pipeline** → Para atacar codebases desconocidas
4. **Web Research** → Para problemas sin documentación local

## Añadir Skills

1. `cp -r master-skills/_template master-skills/categoria/nombre`
2. Completar `SKILL.md` siguiendo `SKILLS_STANDARDS.md`
3. Registrar en `skill-registry.json`
4. Actualizar este README

---
*26 skills. Built from 2,500+ repos, AGENTS.md standard, Code RAG research (2026), and production AI agent patterns.*
