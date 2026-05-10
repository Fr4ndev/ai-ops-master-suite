---
name: cloud-cost-optimizer
description: "Analysis and automated reduction of cloud infrastructure spending. Use for: identifying waste, rightsizing resources, and optimizing cloud bills."
---

# Cloud Cost Optimizer

Optimiza tu inversión en la nube mediante el análisis inteligente del consumo y la aplicación de estrategias de ahorro automáticas.

## 🧠 Estrategias de Optimización

### 1. Identificación de Desperdicio
- Detección de recursos inactivos o infrautilizados (zombie resources).
- Análisis de almacenamiento huérfano (volúmenes no adjuntos, snapshots antiguos).

### 2. Ajuste de Dimensiones (Rightsizing)
- Recomendaciones de cambio de tipo de instancia basadas en el uso real de CPU/Memoria.
- Optimización de niveles de servicio en bases de datos y almacenamiento.

### 3. Automatización de Horarios
- Apagado automático de entornos de desarrollo/pruebas fuera de horario laboral.

## 🛠️ Guía de Ahorro (Walkthrough)

1. **Análisis**: Ejecuta `scripts/cost_audit.py` para obtener un desglose del gasto.
2. **Recomendación**: Revisa el informe `savings_plan.md` con las acciones sugeridas.
3. **Ejecución**: Activa el script `scripts/apply_optimizations.sh` para realizar los cambios (requiere confirmación).
4. **Seguimiento**: Monitorea la reducción del gasto en el dashboard integrado.

---
*Eficiencia financiera en la nube*
