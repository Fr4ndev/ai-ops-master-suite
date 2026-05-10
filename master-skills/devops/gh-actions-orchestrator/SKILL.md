---
name: gh-actions-orchestrator
description: "Management and validation of complex CI/CD workflows. Use for: optimizing GitHub Actions, ensuring security in pipelines, and debugging CI failures."
---

# GitHub Actions Orchestrator

Gestiona y optimiza tus flujos de trabajo de CI/CD en GitHub para asegurar despliegues rápidos, seguros y fiables.

## 🧠 Capacidades de Pipeline

### 1. Validación de Workflows
- Análisis estático de archivos YAML para detectar errores de sintaxis o lógica.
- Verificación de seguridad en el uso de secrets y permisos de tokens.

### 2. Optimización de Rendimiento
- Identificación de cuellos de botella en los tiempos de ejecución.
- Sugerencias de caché y paralelización para acelerar los despliegues.

### 3. Depuración de Fallos
- Análisis automático de logs de acciones fallidas para sugerir correcciones.

## 🛠️ Guía de CI/CD (Walkthrough)

1. **Auditoría**: Ejecuta `scripts/workflow_audit.py` sobre la carpeta `.github/workflows/`.
2. **Mejora**: Aplica las optimizaciones de rendimiento sugeridas por el agente.
3. **Monitoreo**: El agente notificará en el canal correspondiente si un despliegue crítico falla.
4. **Seguridad**: Asegura que todos los workflows cumplen con el principio de mínimo privilegio.

---
*Pipelines de alta velocidad y máxima seguridad*
