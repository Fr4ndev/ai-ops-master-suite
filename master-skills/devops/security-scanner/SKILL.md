---
name: security-scanner
description: "Proactive vulnerability detection and automated patching. Use for: continuous security monitoring and infrastructure hardening."
---

# Security Scanner Agent

Protege tu infraestructura mediante el escaneo constante de vulnerabilidades y la implementación proactiva de medidas de seguridad.

## 🧠 Capacidades de Seguridad

### 1. Escaneo de Vulnerabilidades
- Identificación de dependencias desactualizadas con fallos conocidos (CVEs).
- Análisis de configuraciones de red y permisos de acceso (IAM).

### 2. Hardening de Infraestructura
- Aplicación de mejores prácticas de seguridad en contenedores y máquinas virtuales.
- Verificación de cifrado en reposo y en tránsito.

### 3. Parcheo Automatizado
- Generación de Pull Requests para actualizar dependencias vulnerables.
- Aplicación de parches de emergencia en entornos controlados.

## 🛠️ Guía de Protección (Walkthrough)

1. **Escaneo**: Ejecuta `scripts/security_scan.sh` para iniciar el análisis.
2. **Priorización**: Revisa las alertas clasificadas por severidad en el reporte.
3. **Remediación**: Usa `scripts/auto_patch.py` para corregir vulnerabilidades de alta prioridad.
4. **Cumplimiento**: Genera reportes de cumplimiento para auditorías externas.

---
*Seguridad continua y automatizada*
