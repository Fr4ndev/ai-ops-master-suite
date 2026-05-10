import os
import json
from pathlib import Path
from sema4ai.actions import action
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

TEMPLATE_PATH = Path(__file__).parent.parent.parent / "_template"

@action
def create_new_skill(name: str, category: str, description: str) -> str:
    """
    Creates a new agent skill following the Master Suite standards.

    Args:
        name: The name of the new skill (kebab-case).
        category: The category (e.g., meta, devops, finance).
        description: A brief description of the skill.

    Returns:
        A success message with the path to the new skill or an error message.
    """
    try:
        target_dir = Path(__file__).parent.parent.parent / category / name
        
        if target_dir.exists():
            return f"Error: Skill '{name}' already exists in category '{category}'."

        # Create directories
        target_dir.mkdir(parents=True, exist_ok=True)
        (target_dir / "scripts").mkdir(exist_ok=True)

        # Copy and customize templates
        for file_name in ["SKILL.md", "action.py"]:
            template_file = TEMPLATE_PATH / file_name
            if template_file.exists():
                content = template_file.read_text()
                content = content.replace("skill-name", name).replace("Skill Name", name.replace("-", " ").title())
                content = content.replace("Brief description of what this skill does.", description)
                (target_dir / file_name).write_text(content)

        # Create basic README
        readme_content = f"# {name.replace('-', ' ').title()}\n\n{description}\n\n## Setup\nRun `pip install -r requirements.txt`"
        (target_dir / "README.md").write_text(readme_content)
        (target_dir / "requirements.txt").write_text("sema4ai-actions\n")

        logger.info(f"Skill '{name}' created successfully at {target_dir}")
        return f"Success: Skill '{name}' created at {target_dir}. Don't forget to update skill-registry.json!"

    except Exception as e:
        logger.error(f"Failed to create skill: {str(e)}")
        return f"Error: {str(e)}"

if __name__ == "__main__":
    # Test local
    print(create_new_skill("test-auto-skill", "meta", "A skill created by the automated creator."))
