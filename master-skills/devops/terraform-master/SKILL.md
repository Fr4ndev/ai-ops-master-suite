---
name: terraform-master
description: "Professional infrastructure-as-code orchestration. Use for: managing cloud resources, importing state, and validating HCL code."
---

# Terraform Master

Domina la infraestructura como código (IaC) mediante la gestión avanzada de recursos en la nube con Terraform.

## 🧠 Capacidades de Infraestructura

### 1. Gestión de Estado e Importación
- Escaneo de recursos existentes en la nube para su importación masiva al estado de Terraform.
- Sincronización de recursos manuales con configuraciones de código.

### 2. Validación y Estilo
- Aplicación de guías de estilo oficiales de HashiCorp.
- Validación estática de archivos HCL para prevenir errores antes del despliegue.

### 3. Orquestación Multi-Entorno
- Gestión de "stacks" complejos a través de múltiples regiones y cuentas.

## 🛠️ Guía Operativa (Walkthrough)

1. **Escaneo**: Ejecuta `scripts/cloud_discovery.sh` para identificar recursos sin seguimiento.
2. **Importación**: Usa `scripts/auto_import.py` para generar los bloques de configuración necesarios.
3. **Validación**: Ejecuta `terraform plan` y el linter interno para asegurar la calidad.
4. **Despliegue**: Aplica los cambios con un flujo de aprobación controlado.

---
*Infraestructura robusta y escalable para la era de la IA*
