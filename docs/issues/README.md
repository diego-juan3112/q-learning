# Cuerpos de las issues

Cada archivo es **el mismo texto** que la issue en GitHub, versionado para que los integrantes y los asistentes de IA lo lean sin salir del repositorio.

- El *frontmatter* YAML (entre `---`) resume título, milestone, asignado, labels, dependencias (`depende_de`) y R-ids.
- Las referencias `{{P1-03}}` corresponden a issues de GitHub: P1-00…P1-09 = #1–#10, P2-00…P2-09 = #11–#20, P3-00…P3-09 = #21–#30.
- Si cambias una issue en GitHub, actualiza también su archivo (o al revés) para que no se desincronicen.

## Estructura de cada issue

| Sección | Para qué sirve |
|---|---|
| 🎯 Objetivo | Qué queda hecho al cerrar la issue. |
| 📚 Qué vas a aprender | Conceptos de RL y de programación que practica la issue, con enlaces. |
| 📄 Requisitos que cubre | R-ids de `docs/enunciado.md`. |
| 📂 Archivos | Los únicos archivos que debes tocar. |
| 🔌 Contratos | Qué leer en `contracts/` antes de empezar. |
| 🪜 Pasos sugeridos | Un camino posible, en orden. |
| ✅ Criterios de aceptación | La lista que debe estar marcada para cerrar. |
| 🧪 Cómo verificar | Comandos o comprobaciones concretas. |
| 🔗 Dependencias | De qué issue depende (casi siempre de ninguna). |
| 🤖 Notas para la IA acompañante | Pistas para el asistente, que sigue `AGENTS.md`. |
