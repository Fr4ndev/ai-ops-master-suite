---
name: self-healing-agent
description: "Autonomous infrastructure remediation and fault tolerance. Use for: real-time incident response, service recovery, and automated rollbacks."
---

# Self-Healing Agent

Un sistema autónomo diseñado para detectar fallos en la infraestructura y aplicar medidas correctivas de forma inmediata, minimizando el tiempo de inactividad.

## 🧠 Ciclo de Remediación

### 1. Detección de Incidentes
- Monitoreo constante de métricas críticas y logs de errores.
- Identificación de patrones de fallo conocidos.

### 2. Diagnóstico y Decisión
- Análisis de la causa raíz (Root Cause Analysis).
- Selección de la estrategia de recuperación más adecuada (reinicio, rollback, escalado).

### 3. Ejecución y Validación
- Aplicación de la medida correctiva.
- Verificación de que el sistema ha vuelto a un estado saludable.

## 🛠️ Guía de Emergencia (Walkthrough)

1. **Configuración**: Define los umbrales de alerta en `config/thresholds.yaml`.
2. **Activación**: El agente se activa automáticamente ante una anomalía.
3. **Registro**: Consulta `logs/remediation.log` para ver las acciones tomadas por el agente.
4. **Post-Mortem**: Revisa el informe generado para prevenir futuros incidentes.

---
*Resiliencia operativa autónoma*
