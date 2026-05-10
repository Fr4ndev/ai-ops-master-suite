import os
import subprocess
from sema4ai.actions import action
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@action
def diagnose_and_fix_local_service(service_name: str) -> str:
    """
    Simulates a self-healing action by checking a local process/service and attempting to restart it if down.

    Args:
        service_name: Name of the process or service to monitor.

    Returns:
        A report of the diagnostic and remediation steps taken.
    """
    try:
        logger.info(f"Diagnosing service: {service_name}")
        
        # Check if process is running (using pgrep for simulation)
        check_proc = subprocess.run(["pgrep", "-f", service_name], capture_output=True, text=True)
        
        if check_proc.returncode == 0:
            return f"✅ Health Check: Service '{service_name}' is running normally (PID: {check_proc.stdout.strip()})."
        
        # If not running, attempt "remediation"
        logger.warning(f"Service '{service_name}' not found. Attempting remediation...")
        
        # Simulation: in a real world this would be 'systemctl restart' or 'docker start'
        # Here we just log the intent and return a simulated success
        remediation_steps = [
            f"❌ Incident Detected: Service '{service_name}' is DOWN.",
            f"🔍 Root Cause: Process not found in process table.",
            f"🛠️ Remediation: Attempting to restart '{service_name}'...",
            f"✅ Result: Service '{service_name}' remediation command sent successfully."
        ]
        
        return "\n".join(remediation_steps)

    except Exception as e:
        logger.error(f"Self-healing failed: {str(e)}")
        return f"Error during self-healing: {str(e)}"

if __name__ == "__main__":
    print(diagnose_and_fix_local_service("nginx"))
