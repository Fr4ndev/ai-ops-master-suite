# Contribuyendo a Master Skills 🤝

¡Gracias por querer mejorar la **AI Ops Master Suite**! Sigue esta guía para asegurar que tus contribuciones sean aceptadas rápidamente.

## 🛠️ Cómo Añadir una Nueva Skill

1.  **Copia la Plantilla**: Usa la carpeta `_template/` como punto de partida.
    ```bash
    cp -r master-skills/_template master-skills/categoria/mi-nueva-skill
    ```
2.  **Implementa la Lógica**: Escribe el código funcional en `action.py` y añade scripts de apoyo en `scripts/`.
3.  **Documenta**: Completa el `SKILL.md` y el `README.md` siguiendo los [Estándares de Calidad](./SKILLS_STANDARDS.md).
4.  **Registra**: Añade tu nueva habilidad al archivo `skill-registry.json` con el estado `in-progress`.
5.  **Prueba**: Asegúrate de que `python action.py` funciona correctamente en tu entorno local.

## 📝 Reglas de Oro
- **No subas secretos**: Nunca incluyas API keys o tokens en el código. Usa variables de entorno.
- **Mensajes de Commit**: Usa mensajes claros y descriptivos (ej. `feat(meta): add self-improving-logic to skill-creator`).
- **Compatibilidad**: Asegúrate de que tu código funciona con Python 3.11+.

---
*¡Construyamos el futuro de la IA juntos!*
