---
name: skill-discovery
description: "Dynamic identification and cataloging of available agent skills. Use for: expanding the agent's toolbox and understanding available capabilities."
---

# Skill Discovery & Registry

Permite a los agentes explorar, identificar y catalogar automáticamente todas las habilidades disponibles en el entorno operativo.

## 🧠 Flujo de Descubrimiento

### 1. Escaneo de Entorno
- Buscar archivos `SKILL.md` o `README.md` en directorios predefinidos.
- Extraer metadatos: nombre, descripción, capacidades y comandos.

### 2. Registro Dinámico
- Mantener un archivo `skill-registry.json` actualizado con todas las habilidades encontradas.
- Categorizar las habilidades según su dominio (DevOps, Meta, Finanzas, etc.).

### 3. Sugerencia de Habilidades
- Recomendar habilidades relevantes basadas en la tarea actual del usuario.

## 🛠️ Guía de Uso (Walkthrough)

1. **Sincronización**: Ejecuta `scripts/refresh_registry.py` para actualizar el catálogo.
2. **Búsqueda**: Usa `scripts/search_skill.py --query "palabra-clave"` para encontrar la herramienta adecuada.
3. **Detalle**: Lee el `SKILL.md` de la habilidad descubierta para entender cómo usarla.

---
*El mapa de capacidades para agentes autónomos*
