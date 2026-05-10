# 🤖 Master Skill: Agentic Project Setup

## Purpose
Standardize the creation of agent-ready projects. When starting a new project or adding agent capabilities to an existing one, follow this protocol.

## Standard Project Structure
```
project_name/
├── AGENTS.md                    ← Agent manual (self-cognition)
├── README.md                    ← Human documentation
├── .gitignore
├── .agent/
│   ├── skill-self-cognition.md  ← Self-improvement protocol
│   └── update-context.sh        ← Live context snapshot generator
└── [project files...]
```

## AGENTS.md Template Structure
1. **Project Identity** — What is this project?
2. **Architecture** — Diagram and layers
3. **File Map** — Key files and their purpose
4. **Available Actions** — Tools/agents available with args & returns
5. **API Endpoints** — Routes and methods
6. **Runtime Requirements** — Self-check health commands
7. **Configuration** — Environment variables table
8. **Common Failure Modes** — Known issues and fixes
9. **Key Technical Details** — Specific architecture decisions
10. **Context Refresh** — How to update live context
11. **Self-Improvement Protocol** — Rules for agent self-maintenance

## update-context.sh Template Structure
```bash
#!/bin/bash
# Generate: timestamp, project info, health checks, code files, status info
```

## When to Apply This Setup
- Starting a new project from scratch
- Converting an existing project to be agent-ready
- Adding MCP/tools to an existing codebase
- Standardizing multiple projects in a monorepo

## Agent Rules
- AGENTS.md must be updated whenever code changes
- update-context.sh must reflect actual file paths
- Health checks must use real endpoints
- Configuration table must match actual environment variables
- File map must be accurate and current
