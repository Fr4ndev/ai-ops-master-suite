# 🔎 Master Skill: Web Research & Knowledge Gathering (Enhanced)

> **Source**: Effective technical research patterns for AI agents + documentation validation standards

## Purpose
Systematic approach to finding, validating, and applying information from the web.

## Research Protocol

### Phase 1: Define the Question
```
What exactly am I trying to figure out?
What version/technology is involved?
What error message or behavior am I seeing?
```

### Phase 2: Search Effectively
```
Best query patterns:
- Exact error message in quotes: "ModuleNotFoundError: No module named 'xyz'"
- Version-specific: "FastAPI 0.100 async dependency injection"
- Platform-specific: "ubuntu 22.04 docker compose permission denied"
- Official docs prefix: site:docs.python.org asyncio timeout
```

### Phase 3: Fetch & Validate
```
1. Search for the most relevant page
2. Fetch the URL
3. Check the publication date (prefer <12 months old)
4. Cross-reference with at least one other source
5. Verify against official documentation when possible
```

### Phase 4: Apply & Test
```
1. Extract the specific solution/pattern
2. Test it in a small, isolated way FIRST
3. If it works, integrate into the project
4. If it doesn't, try the next source
```

## Source Quality Hierarchy
| Tier | Source | Trust Level |
|------|--------|-------------|
| 🟢 1 | Official documentation | Always authoritative |
| 🟢 2 | Official GitHub repos | Usually correct |
| 🟡 3 | Stack Overflow (high votes, recent) | Generally reliable |
| 🟡 4 | Technical blogs from known companies | Usually good |
| 🔴 5 | Random forums, old posts (>3 years) | Verify carefully |
| 🔴 6 | AI-generated answers | Always verify |

## Knowledge Validation Rules
- ALWAYS cite the source when using information from web
- Mark info as "[potentially outdated]" if source is >1 year old
- If two sources conflict, present both and let user decide
- NEVER hallucinate documentation — always fetch real URLs
- Test code examples before suggesting them
