import os
from pathlib import Path
from sema4ai.actions import action
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@action
def audit_repository_health(repo_path: str) -> str:
    """
    Performs a health audit on a local repository.

    Args:
        repo_path: The absolute path to the repository to audit.

    Returns:
        A markdown report of the repository health.
    """
    try:
        path = Path(repo_path)
        if not path.exists() or not path.is_dir():
            return f"Error: Path '{repo_path}' is not a valid directory."

        report = [f"# Repo Health Report: {path.name}\n"]
        
        # 1. Essential Files
        essentials = ["README.md", "LICENSE", ".gitignore"]
        report.append("## 📄 Essential Files")
        for file in essentials:
            status = "✅ Found" if (path / file).exists() else "❌ Missing"
            report.append(f"- **{file}**: {status}")

        # 2. Large Files Check
        report.append("\n## 🐘 Large Files (> 1MB)")
        large_files = []
        for root, _, files in os.walk(path):
            if ".git" in root: continue
            for f in files:
                f_path = Path(root) / f
                if f_path.stat().st_size > 1024 * 1024:
                    large_files.append(f"{f_path.relative_to(path)} ({f_path.stat().st_size // 1024} KB)")
        
        if large_files:
            for lf in large_files:
                report.append(f"- {lf}")
        else:
            report.append("- No large files found.")

        # 3. Security Scan (Basic)
        report.append("\n## 🛡️ Security Scan (Basic)")
        potential_secrets = []
        # Simplified secret detection logic
        keywords = ["API_KEY", "SECRET", "PASSWORD", "TOKEN"]
        for root, _, files in os.walk(path):
            if ".git" in root: continue
            for f in files:
                if f.endswith((".env", ".json", ".yaml", ".yml", ".py")):
                    f_path = Path(root) / f
                    try:
                        content = f_path.read_text(errors='ignore')
                        for kw in keywords:
                            if kw in content.upper():
                                potential_secrets.append(f"{f_path.relative_to(path)} (contains {kw})")
                                break
                    except:
                        pass
        
        if potential_secrets:
            report.append("⚠️ Potential secrets found in:")
            for ps in potential_secrets:
                report.append(f"- {ps}")
        else:
            report.append("✅ No obvious secrets found.")

        return "\n".join(report)

    except Exception as e:
        logger.error(f"Audit failed: {str(e)}")
        return f"Error: {str(e)}"

if __name__ == "__main__":
    print(audit_repository_health("/home/ubuntu/ai-ops-master-suite"))
