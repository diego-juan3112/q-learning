# Instrucciones para GitHub Copilot

Las reglas completas de este repositorio están en [`AGENTS.md`](../AGENTS.md). Léelo y síguelo. Las más importantes:

- Responde en español. Antes de proponer código, lee la issue activa (`docs/issues/`), los contratos (`contracts/`) y el enunciado (`docs/enunciado.md`).
- **Prohibido** hacer commits, push, tags o PRs, y agregar `Co-Authored-By`, "Generated with" o cualquier firma de IA en commits, PRs, código o notebooks. Solo los tres integrantes firman el trabajo.
- Edita solo los archivos del dueño de la issue (`.github/CODEOWNERS`).
- Nunca inventes resultados: las interpretaciones usan los números reales del notebook ejecutado.
- En Q-learning, `terminado` anula el término futuro y `truncado` no. La evaluación no explora ni modifica Q.
