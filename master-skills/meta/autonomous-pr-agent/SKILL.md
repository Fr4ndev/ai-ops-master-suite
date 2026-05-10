---
name: autonomous-pr-agent
description: "End-to-end automation of the Pull Request lifecycle. Use for: automated code review, labeling, and description generation based on git diffs."
---

# Autonomous PR Agent

Automatiza la gestión de Pull Requests, asegurando que cada cambio de código esté bien documentado, categorizado y revisado.

## 🧠 Flujo de Trabajo Operativo

### 1. Análisis de Diferencias (Diff Analysis)
- Escanear los cambios realizados en la rama actual.
- Identificar los módulos afectados y la naturaleza del cambio (bugfix, feature, refactor).

### 2. Generación de Metadatos
- Crear descripciones de PR informativas basadas en los cambios detectados.
- Asignar etiquetas automáticas (labels) según el impacto del código.

### 3. Revisión de Calidad (Automated Review)
- Verificar el cumplimiento de estándares de estilo.
- Detectar posibles errores comunes o falta de pruebas unitarias.

## 🛠️ Guía de Uso (Walkthrough)

1. **Preparación**: Asegúrate de estar en una rama con cambios confirmados (committed).
2. **Ejecución**: Ejecuta `scripts/generate_pr_summary.py` para obtener un borrador de la descripción.
3. **Publicación**: Usa el CLI de GitHub (`gh pr create`) integrando la descripción generada.
4. **Seguimiento**: El agente monitoreará el estado de las comprobaciones de CI y notificará si hay fallos.

---
*Optimizado para flujos de trabajo de GitHub y AI-Ops*
