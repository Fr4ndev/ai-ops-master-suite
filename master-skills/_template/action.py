from sema4ai.actions import action
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@action
def execute_skill_task(param: str) -> str:
    """
    Brief description of the action for the AI agent.

    Args:
        param: Description of the parameter.

    Returns:
        A message indicating the result of the operation.
    """
    try:
        logger.info(f"Executing task with param: {param}")
        # Logic goes here
        return f"Successfully executed task with: {param}"
    except Exception as e:
        logger.error(f"Error executing task: {str(e)}")
        return f"Error: {str(e)}"

if __name__ == "__main__":
    # Test the action locally
    print(execute_skill_task("test_value"))
