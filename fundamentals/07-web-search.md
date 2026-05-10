# 🔎 Master Skill: Web Research & Knowledge Fetching

## Purpose
Systematic approach to researching technical information, fetching documentation, and gathering knowledge from the web to solve any technical problem.

## Protocols

### 1. Effective Search Queries
- Use specific error messages in quotes: `"ConnectionError: Connection refused"`
- Include version numbers: `"FastAPI 0.111" async dependency injection`
- Combine with platform: `"docker compose" python "exec format error"`
- Use site: for authoritative sources: `site:docs.python.org asyncio gather`

### 2. URL Fetching Strategy
When fetching documentation or code samples:
```
1. Search for the most relevant URL
2. Fetch the URL content
3. Extract the specific section needed
4. Verify the information is current and applicable
5. Cite the source when using the information
```

### 3. Research Checklist
- [ ] What exact problem am I trying to solve?
- [ ] What is the technology stack involved?
- [ ] Are there version-specific considerations?
- [ ] Is this a known issue with documented workarounds?
- [ ] What are the most authoritative sources for this topic?

### 4. Knowledge Validation
- Cross-reference multiple sources
- Check dates — prefer information from the last 12 months
- Verify against official documentation when possible
- Test any code samples before suggesting them

## Agent Rules
- Always cite sources when providing information from the web
- Mark information as potentially outdated if source is old
- If conflicting information found, present both sides
- Never hallucinate documentation — fetch it from real URLs
