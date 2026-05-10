# 🛠️ Master Skill: Git Operations

## Purpose
Universal git operations that work on ANY project repository. The agent uses this skill
to stage, commit, push, branch, and manage version control efficiently.

## Protocols

### 1. Safe Commit & Push
```bash
# Always verify before committing
git diff --staged --stat          # What's being committed?
git diff --staged --name-only     # File list

# Semantic commit message format
# type(scope): description
# types: feat, fix, chore, docs, refactor, test, perf, style, ci, build, revert

# Push with fallback for credential issues
git push origin HEAD -u 2>/dev/null || \
  echo "⚠️ Push failed: configure git credentials or use SSH key"
```

### 2. Branch Strategy
- Always check current branch: `git branch --show-current`
- Create new branch for features: `git checkout -b feat/add-xyz`
- Before switching: ensure working tree is clean or stashed

### 3. Health Check
```bash
# Status
git status --short

# Last 3 commits
git log --oneline -3

# Remote check
git remote -v
```

### 4. Multi-Remote Support (GitHub + GitLab)
```bash
# Detect which remotes exist
git remote -v

# Push to specific remote
git push github main
git push gitlab main

# Add remote if missing
git remote add gitlab git@gitlab.com:user/project.git
```

## Rules
- NEVER commit without `git diff --staged` review
- NEVER force push (`-f`) unless explicitly requested
- Use `git stash` before branch switches with dirty tree
- Always pull before push when team collaboration is active
- Tag releases: `git tag -a v1.0.0 -m "Release v1.0.0"`

## Agent Integration
When working on any project, after making changes:
1. Run `git status --short`
2. `git add -A` (or selective adds)
3. Generate semantic commit message from changes
4. `git commit -m "message"`
5. `git push origin <branch>` (with error handling)
