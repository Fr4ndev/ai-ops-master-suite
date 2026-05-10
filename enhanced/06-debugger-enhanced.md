# 🐛 Master Skill: Systematic Debugging (Enhanced)

> **Enhanced edition**: Combines original 06-debugger protocol + debug-pro cognitive loop + distributed debugging patterns.

## Purpose
Methodical approach to diagnosing and resolving issues in any system, from simple local bugs to complex distributed failures.

## Debugging Protocol

### Step 1: Reproduce the Problem
```bash
echo "=== EXPECTED ==="
echo "=== ACTUAL ==="
echo "=== REPRODUCTION STEPS ==="
```

### Step 2: Gather Context
```bash
git log --oneline -10                          # What changed?
systemctl status service_name 2>/dev/null       # System status
ps aux | grep service_name                      # Process check
ss -tlnp | grep PORT                            # Port check
```

### Step 3: Check Logs
```bash
journalctl -u service_name --no-pager -n 50    # System logs
tail -100 /var/log/app.log                      # App logs
tail -f app.log 2>/dev/null &                   # Live watch
```

### Step 4: Isolate
```bash
python3 -c "import module; print('OK')" 2>&1   # Module test
curl -s http://localhost:PORT/health            # Endpoint test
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
git diff                    # Document changes
# Re-run reproduction steps # Verify fix
```

## Cognitive Loop (Pro)

1. **Trace**: Capture full error logs and stack traces
2. **Isolate**: Identify the specific module or line of failure
3. **Hypothesize**: Formulate 2-3 potential causes based on patterns
4. **Test**: Execute small-scale tests to validate hypothesis
5. **Fix**: Apply permanent solution, verify with regression tests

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

## Distributed/Docker Debugging

```bash
# Container crash loop
docker logs -f container_name --tail=100

# Network issues between services
docker network inspect network_name
docker exec container_name curl -s http://other:port/health

# Resource exhaustion
docker stats --no-stream
docker system df

# Orphaned containers/volumes
docker system prune -f
```

## Agent Rules

- NEVER guess — always verify
- Document every step taken
- If stuck after 3 attempts, escalate with full context
- Always leave the system in a clean state
- If fix is temporary, document the permanent solution needed
- For distributed systems: check the network layer FIRST (DNS, ports, firewalls)
- Always run regression tests after fixing
