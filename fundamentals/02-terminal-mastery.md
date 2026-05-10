# 💻 Master Skill: Terminal & System Mastery

## Purpose
Deep Linux/bash mastery for file operations, process management, networking, and system monitoring. The agent uses this to navigate, diagnose, and operate on any Linux system.

## Core Commands

### Navigation & File Operations
```bash
# Recursive listing with sizes
ls -lah | sort -k5 -h

# Find files by type/name
find . -type f -name "*.py" | head -20
find . -type f -newer file.txt           # Modified after X

# Directory tree
tree -L 3 --dirsfirst -I '__pycache__|.git|node_modules'

# Safe directory inspection
du -sh */ 2>/dev/null | sort -rh | head -10

# Create nested dirs
mkdir -p path/to/any/structure
```

### Process Management
```bash
# List all processes
ps aux --sort=-%mem | head -15

# Find process by name
pgrep -fa "python|node|uvicorn"

# Kill safely
kill -15 <pid>      # Graceful SIGTERM
kill -9 <pid>       # Force SIGKILL (last resort)

# Background jobs
jobs -l             # List jobs
fg %1               # Bring to foreground
bg %1               # Continue in background
```

### Network & Ports
```bash
# Listening ports
ss -tlnp | grep -E '80|443|8080|8090|3000'

# Connectivity test
curl -s --connect-timeout 3 http://host:port/endpoint

# DNS & hosts
cat /etc/hosts
nslookup hostname
```

### System Resources
```bash
# Memory, CPU, disk
free -h
df -h /
nproc                 # CPU cores
cat /proc/meminfo | head -3
```

### Text Processing (Grep & Friends)
```bash
# Search across files
grep -rn "pattern" --include="*.py" .
grep -rl "TODO" . | head -10

# Extract JSON values
python3 -c "import json,sys; print(json.load(sys.stdin)['key'])"
```

## Agent Rules
- Always verify paths before destructive operations (`rm`, `mv`)
- Use `set -e` in scripts to fail fast on errors
- Quote all variables: `"$var"` not `$var`
- Test with `echo` before running destructive commands
- Use `timeout 30 command` for commands that might hang
