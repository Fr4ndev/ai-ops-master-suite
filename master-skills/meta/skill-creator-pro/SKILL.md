---
name: skill-creator-pro
description: "Advanced protocol for creating robust, modular, and self-validating Agent Skills. Use for: expanding the agent's capabilities with high-quality, standardized skills."
---

# Skill Creator Pro

Este protocolo avanzado permite a los agentes de IA generar nuevas habilidades que cumplen con los más altos estándares de calidad, modularidad y fiabilidad.

## 🧠 Flujo de Trabajo Operativo

### 1. Definición de la Ontología
- Identificar el propósito único de la habilidad.
- Definir las entradas, salidas y dependencias necesarias.
- Establecer los límites de operación (qué hace y qué NO hace).

### 2. Estructura de Archivos Estándar
Cada habilidad debe contener:
- `SKILL.md`: Documentación operativa para otros agentes.
- `README.md`: Documentación humanizada para desarrolladores.
- `scripts/`: Herramientas ejecutables (Python, Bash, etc.).
- `references/`: Guías, estándares o ejemplos.

### 3. Validación y Salud
- Implementar un script `health-check.sh` para verificar dependencias.
- Realizar pruebas de "dry-run" para asegurar que los comandos son válidos.

## 🛠️ Guía de Implementación (Walkthrough)

1. **Iniciación**: Ejecuta `scripts/init_skill.py --name "nombre-skill"` para generar el andamiaje.
2. **Documentación**: Completa el `SKILL.md` siguiendo la plantilla en `references/template.md`.
3. **Desarrollo**: Escribe los scripts funcionales en la carpeta `scripts/`.
4. **Auditoría**: Ejecuta el auditor de calidad para asegurar que no hay errores de sintaxis o lógica.

---
*Protocolo optimizado para Manus AI*
