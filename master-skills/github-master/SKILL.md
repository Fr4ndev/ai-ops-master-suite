---
name: github-master
description: "Advanced GitHub automation and repository management. Use for: automating issues/PRs, repository health checks, and CI/CD workflow management."
---

# GitHub Master Skill

This skill transforms Manus into a high-level GitHub administrator and automation expert.

## 🧠 Operational Workflows

### 1. Repository Health Audit
- Run `scripts/audit_repo.sh` to check for missing READMEs, LICENSEs, and stale branches.
- Verify GitHub Actions status and identify failing workflows.

### 2. Issue & PR Automation
- Use `scripts/auto_labeler.py` to categorize incoming issues.
- Generate high-quality PR descriptions from git diffs using `references/pr_template.md`.

### 3. CI/CD Management
- Validate `.github/workflows/` files against best practices in `references/workflow_standards.md`.

## 🛠 Bundled Resources
- `scripts/audit_repo.sh`: Shell script for deep repository scanning.
- `references/workflow_standards.md`: Guide for secure and efficient GitHub Actions.
- `templates/issue_templates/`: Pre-defined templates for bug reports and features.
