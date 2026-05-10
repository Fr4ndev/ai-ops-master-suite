# 🚀 Master Skill: Deployment & Service Configuration

## Purpose
Deploy and configure services, manage environment variables, Docker containers, and production readiness.

## Protocols

### 1. Service Health Check Pattern
```bash
# Check if a service is running on a port
curl -s --connect-timeout 3 http://localhost:PORT/health && echo "✅ RUNNING" || echo "❌ DOWN"

# Check process
pgrep -fa "service_name" && echo "✅ Process alive" || echo "❌ No process"
```

### 2. Environment Variable Management
```bash
# List all env vars (redact secrets)
env | grep -v -i "pass\|secret\|key\|token" | sort

# Create .env with proper permissions
cat > .env << 'EOF'
VAR_NAME=value
EOF
chmod 600 .env
```

### 3. Systemd Service Template
```ini
[Unit]
Description=My Service
After=network.target

[Service]
Type=simple
WorkingDirectory=/opt/my-service
ExecStart=/usr/bin/env /opt/my-service/.venv/bin/python main.py
Restart=always
RestartSec=5
Environment=PATH=/opt/my-service/.venv/bin

[Install]
WantedBy=multi-user.target
```

### 4. Docker Quick Reference
```bash
# Build
docker build -t my-service:latest .

# Run
docker run -d --name my-service -p 8080:8080 --restart unless-stopped my-service:latest

# Logs
docker logs -f my-service --tail=100

# Cleanup
docker system prune -f
```

### 5. Production Checklist
- [ ] Health endpoint configured
- [ ] Logs go to stdout/stderr (not file)
- [ ] Resources limits set (CPU, memory)
- [ ] Restart policy configured
- [ ] Secrets not in code or image
- [ ] Monitoring/alerting enabled
- [ ] backups configured (if stateful)

## Agent Rules
- NEVER deploy to production without user confirmation
- Always provide rollback instructions with deployment
- Test health endpoints after deployment
- Document all env vars required
