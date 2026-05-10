---
name: repo-health-auditor
description: "Continuous repository scanning for best practices, security vulnerabilities, and code quality. Use for: maintaining high standards in software projects."
---

# Repo Health Auditor

Garantiza que tus repositorios mantengan un estándar de excelencia mediante escaneos automáticos y proactivos.

## 🧠 Áreas de Auditoría

### 1. Higiene del Repositorio
- Verificación de archivos esenciales: `README.md`, `LICENSE`, `.gitignore`.
- Identificación de ramas inactivas o "stale".
- Chequeo de tamaños de archivos y estructura de carpetas.

### 2. Seguridad y Secretos
- Escaneo de posibles secretos (API keys, tokens) expuestos en el código.
- Verificación de permisos de archivos sensibles.

### 3. Calidad del Código
- Ejecución de linters y herramientas de análisis estático.
- Evaluación de la cobertura de documentación en funciones críticas.

## 🛠️ Guía de Operación (Walkthrough)

1. **Inicio**: Ejecuta `scripts/audit_full.sh` desde la raíz del repositorio.
2. **Reporte**: Revisa el archivo `health_report.md` generado con los hallazgos.
3. **Acción**: El agente sugerirá correcciones automáticas para los problemas de baja complejidad.
4. **Programación**: Configura un "cron job" o acción de GitHub para ejecuciones periódicas.

---
*Mantenimiento preventivo para Agentic DevOps*
