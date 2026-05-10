# Estándares de Agent Skills 🏆

Como **Senior AI Ops Architect**, he definido los siguientes estándares obligatorios para cualquier habilidad dentro de este repositorio.

## 1. Estructura de Directorios
Cada habilidad debe residir en su propia subcarpeta dentro de `master-skills/` con la siguiente estructura:
- `SKILL.md`: Documentación operativa (OODA Loop).
- `action.py`: Implementación de Python compatible con Sema4AI.
- `README.md`: Documentación humanizada y guía de inicio rápido.
- `scripts/`: Scripts de soporte y utilidades.
- `requirements.txt`: Dependencias de Python necesarias.

## 2. Requisitos del Código (`action.py`)
- **Compatibilidad**: Debe usar el decorador `@action` de `sema4ai.actions`.
- **Tipado**: Uso obligatorio de `type hints`.
- **Logging**: Uso de la librería `logging` estándar para trazabilidad.
- **Manejo de Errores**: Bloques `try-except` robustos que retornen mensajes de error claros.

## 3. Requisitos de Documentación (`SKILL.md`)
- **Metadatos**: Frontmatter YAML con `name` y `description`.
- **OODA Loop**: Explicación clara de las fases Observar, Orientar, Decidir y Actuar.
- **Ejemplos**: Al menos dos ejemplos de uso (uno técnico y uno conversacional).

## 4. Proceso de Validación
Antes de marcar una habilidad como `ready` en el `skill-registry.json`, debe:
1.  Pasar un linter de Python (flake8/black).
2.  Ser validada mediante un `health-check.sh` que verifique dependencias.
3.  Tener un `action.py` funcional que pueda ejecutarse localmente.

---
*Mantener estos estándares es responsabilidad de todos los contribuidores.*
