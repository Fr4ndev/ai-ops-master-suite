# 🔍 Master Skill: Code Quality & Review

## Purpose
Systematic code analysis, linting, refactoring suggestions, and quality assurance across any codebase.

## Protocols

### 1. Code Review Checklist
When reviewing code:
- [ ] Naming: variables/functions are descriptive and consistent
- [ ] Error handling: exceptions caught and logged appropriately
- [ ] No hardcoded secrets or credentials
- [ ] Function length: <50 lines per function (general rule)
- [ ] DRY: no duplicated logic that could be extracted
- [ ] Type hints: Python files use type annotations
- [ ] Comments: explain WHY, not WHAT (except for complex logic)

### 2. Python-Specific Checks
```bash
# Syntax validation
python3 -m py_compile file.py

# Check for PEP 8 violations
python3 -m pycodestyle --max-line-length=120 .

# Check unused imports
python3 -m pyflakes .
```

### 3. Security Scan
```bash
# Find hardcoded secrets
grep -rn "password\|api_key\|secret\|token" --include="*.py" --include="*.js" --include="*.env" .

# Find eval/exec (code injection risk)
grep -rn "eval(\|exec(\|__import__" --include="*.py" .

# Check for shell injection
grep -rn "os.system\|subprocess.*shell=True" --include="*.py" .
```

### 4. Refactoring Suggestions Template
When suggesting refactoring:
```
FILE: path/to/file.py
ISSUE: Description of the problem
CURRENT: ```[snippet of current code]```
PROPOSED: ```[snippet of improved code]```
RATIONALE: Why this is better (performance, readability, maintainability)
```

## Agent Rules
- NEVER modify code without explicit user confirmation
- Suggest improvements, don't rewrite silently
- If suggesting security fix, mark as HIGH priority
- Always show diff before applying changes
