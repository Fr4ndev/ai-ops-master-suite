import os
import yaml
from pathlib import Path
from sema4ai.actions import action
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@action
def validate_github_workflows(repo_path: str) -> str:
    """
    Validates GitHub Actions workflow files for syntax and security best practices.

    Args:
        repo_path: Path to the local repository.

    Returns:
        A report of the workflow validation.
    """
    try:
        workflow_dir = Path(repo_path) / ".github" / "workflows"
        if not workflow_dir.exists():
            return "Info: No GitHub workflows found in this repository."

        report = ["# GitHub Actions Workflow Audit\n"]
        files = list(workflow_dir.glob("*.yml")) + list(workflow_dir.glob("*.yaml"))
        
        if not files:
            return "Info: No YAML files found in .github/workflows/."

        for wf_file in files:
            report.append(f"## 📄 Workflow: {wf_file.name}")
            try:
                with open(wf_file, 'r') as f:
                    data = yaml.safe_load(f)
                
                # Basic Syntax Check
                report.append("- ✅ Syntax: Valid YAML")
                
                # Security Best Practices
                # 1. Check for 'permissions' block
                if 'permissions' in data:
                    report.append("- ✅ Security: Defines explicit permissions")
                else:
                    report.append("- ⚠️ Security: Missing explicit 'permissions' block (defaults to broad access)")
                
                # 2. Check for hardcoded secrets (basic)
                content = wf_file.read_text()
                if "GH_TOKEN" in content or "GITHUB_TOKEN" in content:
                    if "${{ secrets." not in content and "${{ github.token }}" not in content:
                        report.append("- ❌ Security: Potential hardcoded token detected!")
                
            except Exception as e:
                report.append(f"- ❌ Error parsing file: {str(e)}")

        return "\n".join(report)

    except Exception as e:
        logger.error(f"Workflow validation failed: {str(e)}")
        return f"Error: {str(e)}"

if __name__ == "__main__":
    # Test local
    print(validate_github_workflows("/home/ubuntu/ai-ops-master-suite"))
