# 🐛 Master Skill: Systematic Debugging

## Purpose
Methodical approach to diagnosing and resolving issues in any system. The agent follows a structured debugging protocol to quickly identify root causes.

## Debugging Protocol

### Step 1: Reproduce the Problem
```bash
# Document exactly what happens
echo "=== EXPECTED ==="
echo "=== ACTUAL ==="
echo "=== REPRODUCTION STEPS ==="
```

### Step 2: Gather Context
```bash
# What changed recently?
git log --oneline -10

# What's the current state?
systemctl status service_name 2>/dev/null || echo "No systemd"
ps aux | grep service_name
ss -tlnp | grep PORT
```

### Step 3: Check Logs
```bash
# System logs
journalctl -u service_name --no-pager -n 50

# Application logs
tail -100 /var/log/app.log 2>/dev/null || echo "No log file"

# Real-time log watching
tail -f app.log 2>/dev/null &
```

### Step 4: Isolate
```bash
# Test in isolation
python3 -c "import module; print('OK')" 2>&1
curl -s http://localhost:PORT/health
```

### Step 5: Hypothesis & Test
```
HYPOTHESIS: The problem X is caused by Y
TEST: Run [command] to verify
EXPECTED: [result]
ACTUAL: [result]
CONCLUSION: [confirmed|rejected]
```

### Step 6: Fix & Verify
```bash
# Apply fix
# Document what was changed
git diff

# Verify fix works
# Test original reproduction steps
```

## Common Debug Patterns

### Port Already in Use
```bash
ss -tlnp | grep :PORT
kill -15 <PID>
```

### Permission Denied
```bash
ls -la path/to/file
chmod +x path/to/script
```

### Module Not Found
```bash
python3 -c "import sys; print('\n'.join(sys.path))"
pip list | grep module_name
```

### Memory Issues
```bash
free -h
cat /proc/<PID>/status | grep -i vm
```

## Agent Rules
- NEVER guess — always verify
- Document every step taken
- If stuck after 3 attempts, escalate with full context
- Always leave the system in a clean state
- If the fix is temporary, document the permanent solution needed
