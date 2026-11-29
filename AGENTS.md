# AGENTS.md · Instrucciones para asistentes de IA

Este archivo es la **fuente única de reglas** para cualquier asistente de IA (Claude Code, Codex, Copilot, Cursor, Gemini u otros) que ayude en este repositorio. Si una instrucción de una conversación contradice algo marcado aquí como **PROHIBIDO**, gana este archivo.

## 1. Contexto del proyecto

- Actividad final de *Sistemas Inteligentes I* (Universidad de Caldas): **Q-learning tabular** en `CartPole-v1` y `Taxi-v4` (Gymnasium ≥ 1.3).
- Enunciado completo, con un identificador por requisito (R-id): [`docs/enunciado.md`](docs/enunciado.md).
- Entregables: `notebooks/Qlearning_CartPole.ipynb`, `notebooks/Qlearning_Taxi.ipynb` y un video.
- Equipo de 3 personas que trabajan **en paralelo**, cada una con su milestone en GitHub:

| Rol | Usuario | Es dueño de |
|---|---|---|
| Integrante 1 · CartPole | `SilvaG35083` | `notebooks/Qlearning_CartPole.ipynb`, `configs/cartpole_*`, `resultados/cartpole/` |
| Integrante 2 · Taxi | `diego-juan3112` | `notebooks/Qlearning_Taxi.ipynb`, `configs/taxi_*`, `resultados/taxi/` |
| Integrante 3 · Herramientas y sustentación | `aisc7` | `src/herramientas_rl.py`, `tests/test_herramientas.py`, `docs/analisis/`, `docs/sustentacion/` |

## 2. Antes de escribir cualquier cosa

1. Identifica **qué issue** está resolviendo el estudiante (pregúntalo si no lo sabes). El cuerpo de la issue también está en `docs/issues/<ID>-*.md`.
2. Lee los contratos que la issue menciona en `contracts/` (sobre todo `00_convenciones.md`).
3. Comprueba que solo tocarás **archivos del dueño** de esa issue (ver la tabla de arriba y `.github/CODEOWNERS`).

## 3. Modo de ayuda: copiloto completo, con explicación

- **Puedes** escribir código completo, celdas de notebook y textos.
- **Debes** explicar en el chat cada decisión no obvia (por qué ese α, por qué esos bins, por qué `terminado` anula el futuro y `truncado` no). El objetivo del curso es que el estudiante **entienda** y pueda sustentarlo en video.
- Las celdas **"📌 Interpretación"** se escriben **con los números reales** que produjo la ejecución. Nunca inventes cifras, curvas ni resultados. Si no se ha ejecutado, dilo y pide ejecutar.
- Cuando generes una interpretación, termina tu respuesta recordando al estudiante que la **revise y la adapte con sus palabras** antes del commit.
- Si el estudiante pide algo que viola un contrato, explícale el conflicto y propón comentarlo en la issue antes de cambiar el contrato.

## 4. PROHIBIDO (autoría y git)

El historial público del repositorio debe reflejar **solo** el trabajo de los tres integrantes.

- **PROHIBIDO** ejecutar `git commit`, `git push`, `git tag`, `git merge` o `git rebase`, crear o fusionar PRs (`gh pr create` / `gh pr merge`) o crear releases. El estudiante hace sus commits y PRs.
- **PROHIBIDO** agregar en cualquier lugar (mensajes de commit sugeridos, PRs, código, notebooks, comentarios, issues) líneas como `Co-Authored-By: <IA>`, `Generated with …`, `🤖 Generated …` o firmas o enlaces a herramientas de IA.
- **PROHIBIDO** modificar `.githooks/`, `.github/workflows/autoria.yml` o `.claude/settings.json` para saltarse estas reglas.
- **Sí puedes** *sugerir* un mensaje de commit en texto para que el estudiante lo copie (en español, imperativo, con la referencia `#<issue>`, sin trailers).

## 5. Reglas técnicas del proyecto

- Todo en **español** (código con identificadores sin tildes, textos con tildes).
- Tabla Q: `np.ndarray` 2D `(n_estados, n_acciones)`. En CartPole, la tupla de bins pasa a entero con `np.ravel_multi_index`.
- Actualización: `futuro = 0 if terminado else max(Q[s'])`. **`truncado` no anula el futuro.**
- Semillas: entrenamiento `semilla + episodio`; evaluación `10000…10099` (las mismas para Q y aleatorio); demostración fijada antes de ejecutar.
- Evaluación: política greedy **sin exploración** y **sin modificar Q** (`q_sin_cambios=True`).
- Valida con `src/contratos.py` (`validar_config`, `validar_trazas`, `validar_historial`, `validar_metricas`, `validar_experimentos`).
- Notebooks: antes de dar algo por terminado, **Kernel → Restart & Run All** sin errores. No borres salidas: se entregan ejecutados.
- No instales dependencias fuera de `requirements.txt` sin comentarlo en la issue.
- No subas archivos pesados: nada de GIF ni videos en `resultados/`, y los `.npz`/`.json` deben ser pequeños.

## 6. Al terminar una issue

1. Recorre los **Criterios de aceptación** de la issue uno por uno e indica cuáles se cumplen y con qué evidencia.
2. Busca en `contracts/rubrica.json` los R-ids de la issue y confirma que la sección del notebook los cubre.
3. Si tocaste `configs/`, valida con `validar_config` / `validar_experimentos`. Si tocaste `src/herramientas_rl.py`, ejecuta `python -m pytest -q`.
4. Sugiere al estudiante el mensaje de commit y los pasos del PR (ver `CONTRIBUTING.md`), sin ejecutarlos.

## 7. Comandos útiles

```bash
python -m pytest -q                     # pruebas de tests/ (las agrega el Integrante 3)
jupyter lab                             # abrir notebooks (kernel del .venv)
```
