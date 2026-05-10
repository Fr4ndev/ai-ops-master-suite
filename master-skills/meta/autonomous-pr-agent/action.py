import subprocess
from sema4ai.actions import action
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@action
def generate_pr_description(repo_path: str, base_branch: str = "main") -> str:
    """
    Generates a draft PR description based on git diff against a base branch.

    Args:
        repo_path: Path to the local git repository.
        base_branch: The branch to compare against (default: main).

    Returns:
        A markdown formatted PR description draft.
    """
    try:
        # Get git diff summary
        diff_cmd = ["git", "diff", "--stat", base_branch]
        diff_proc = subprocess.run(diff_cmd, cwd=repo_path, capture_output=True, text=True, check=True)
        
        # Get commit messages
        log_cmd = ["git", "log", f"{base_branch}..HEAD", "--oneline"]
        log_proc = subprocess.run(log_cmd, cwd=repo_path, capture_output=True, text=True, check=True)

        description = [
            "# 🚀 Pull Request Draft\n",
            "## 📝 Resumen de Cambios",
            "Esta PR introduce los siguientes cambios principales:",
            log_proc.stdout if log_proc.stdout else "- No hay nuevos commits detectados.",
            "\n## 📊 Estadísticas de Archivos",
            "```",
            diff_proc.stdout if diff_proc.stdout else "No se detectaron cambios.",
            "```",
            "\n## 🛠️ Tipo de Cambio",
            "- [ ] 🐛 Bugfix",
            "- [ ] ✨ Nueva funcionalidad",
            "- [ ] ⚡️ Mejora de rendimiento",
            "- [ ] 📝 Documentación",
            "\n## ✅ Checklist",
            "- [ ] Código probado localmente",
            "- [ ] Documentación actualizada",
            "- [ ] Sigue los estándares del proyecto"
        ]

        return "\n".join(description)

    except Exception as e:
        logger.error(f"PR generation failed: {str(e)}")
        return f"Error: {str(e)}. Asegúrate de que el path sea un repo git válido y la rama base exista."

if __name__ == "__main__":
    # Test local
    print(generate_pr_description("/home/ubuntu/ai-ops-master-suite"))
