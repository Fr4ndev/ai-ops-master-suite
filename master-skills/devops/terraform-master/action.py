import subprocess
from pathlib import Path
from sema4ai.actions import action
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@action
def validate_terraform_config(project_path: str) -> str:
    """
    Validates Terraform HCL configuration files in a directory.

    Args:
        project_path: The path to the directory containing .tf files.

    Returns:
        Validation results or error message.
    """
    try:
        path = Path(project_path)
        if not path.exists() or not path.is_dir():
            return f"Error: '{project_path}' is not a valid directory."

        # Check if terraform is installed
        try:
            subprocess.run(["terraform", "--version"], capture_output=True, check=True)
        except:
            return "Error: Terraform CLI is not installed in the environment."

        # Run terraform init (required for validation)
        logger.info("Initializing Terraform...")
        init_proc = subprocess.run(["terraform", "init", "-backend=false"], cwd=path, capture_output=True, text=True)
        
        # Run terraform validate
        logger.info("Validating Terraform configuration...")
        val_proc = subprocess.run(["terraform", "validate", "-json"], cwd=path, capture_output=True, text=True)
        
        if val_proc.returncode == 0:
            return "Success: Terraform configuration is valid."
        else:
            return f"Error: Validation failed.\n{val_proc.stdout}\n{val_proc.stderr}"

    except Exception as e:
        logger.error(f"Terraform validation failed: {str(e)}")
        return f"Error: {str(e)}"

@action
def format_terraform_files(project_path: str) -> str:
    """
    Automatically formats Terraform HCL files to follow standard style.

    Args:
        project_path: The path to the directory containing .tf files.

    Returns:
        Result of the formatting operation.
    """
    try:
        path = Path(project_path)
        fmt_proc = subprocess.run(["terraform", "fmt", "-recursive"], cwd=path, capture_output=True, text=True)
        
        if fmt_proc.returncode == 0:
            return "Success: Terraform files formatted successfully."
        else:
            return f"Error: Formatting failed.\n{fmt_proc.stderr}"
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    # Test would require terraform installed and a .tf file
    pass
