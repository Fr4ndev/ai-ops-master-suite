import os
import json
from pathlib import Path
from sema4ai.actions import action
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

MASTER_SKILLS_DIR = Path(__file__).parent.parent.parent

@action
def refresh_skill_registry() -> str:
    """
    Scans the master-skills directory and updates the skill-registry.json file.

    Returns:
        A summary of the discovery process.
    """
    try:
        registry_path = MASTER_SKILLS_DIR / "skill-registry.json"
        skills_found = []
        categories = {}

        # Scan directories
        for category_dir in MASTER_SKILLS_DIR.iterdir():
            if category_dir.is_dir() and not category_dir.name.startswith(("_", ".")) and category_dir.name != "core":
                category_name = category_dir.name
                categories[category_name] = []
                
                for skill_dir in category_dir.iterdir():
                    if skill_dir.is_dir() and (skill_dir / "SKILL.md").exists():
                        skill_name = skill_dir.name
                        # Extract description from SKILL.md
                        skill_md = (skill_dir / "SKILL.md").read_text()
                        description = "No description found."
                        for line in skill_md.split("\n"):
                            if line.startswith("description:"):
                                description = line.replace("description:", "").strip().strip('"')
                                break
                        
                        skill_info = {
                            "name": skill_name,
                            "path": f"{category_name}/{skill_name}",
                            "description": description,
                            "status": "ready" if (skill_dir / "action.py").exists() else "in-progress"
                        }
                        skills_found.append(skill_info)
                        categories[category_name].append(skill_name)

        # Update JSON
        registry_data = {
            "last_updated": "2026-05-09", # Static for now or use datetime
            "total_skills": len(skills_found),
            "categories": categories,
            "registry": skills_found
        }

        with open(registry_path, "w", encoding="utf-8") as f:
            json.dump(registry_data, f, indent=2, ensure_ascii=False)

        return f"Success: Registry updated. Found {len(skills_found)} skills across {len(categories)} categories."

    except Exception as e:
        logger.error(f"Failed to refresh registry: {str(e)}")
        return f"Error: {str(e)}"

if __name__ == "__main__":
    print(refresh_skill_registry())
