# Cómo trabajamos

## 1. Organización: un milestone por integrante

| Milestone | Responsable | Issues | Archivos propios |
|---|---|---|---|
| **Integrante 1 · CartPole-v1** | @SilvaG35083 | P1-00 … P1-09 | `notebooks/Qlearning_CartPole.ipynb`, `configs/cartpole_*`, `resultados/cartpole/` |
| **Integrante 2 · Taxi-v4** | @diego-juan3112 | P2-00 … P2-09 | `notebooks/Qlearning_Taxi.ipynb`, `configs/taxi_*`, `resultados/taxi/` |
| **Integrante 3 · Herramientas, análisis y sustentación** | @aisc7 | P3-00 … P3-09 | `src/herramientas_rl.py`, `tests/test_herramientas.py`, `docs/analisis/`, `docs/sustentacion/` |

Cada quien **solo edita sus archivos**. Por eso nunca hay conflictos al fusionar notebooks. Los archivos compartidos (`contracts/`, `src/contratos.py`, `AGENTS.md`) se cambian solo después de acordarlo en una issue.

## 2. Dependencias entre integrantes (solo 2 puntos de espera)

```
P1-00..P1-05  ─┐                                   ┌─> P1-06..P1-09
P2-00..P2-05  ─┼─ (en paralelo, sin esperar a nadie)┼─> P2-06..P2-09
P3-00..P3-05  ─┘      P3-06  publica herramientas-v1 ┘
                                         P1-08 + P2-08 (hallazgos) ─> P3-07 preguntas
                                         todos ─> P3-09 video
```

1. **`herramientas-v1`** (P3-06): desbloquea las gráficas, experimentos, evaluación y demo de P1 y P2 (issues 06–08). Hasta entonces, P1 y P2 avanzan en las issues 00–05, que no dependen de nadie.
2. **Cierre**: P3-07 usa los `resultados/<entorno>/hallazgos.md` de P1 y P2. El video (P3-09) es de los tres.

Las issues que esperan a otra llevan la etiqueta `sincronizacion` e indican exactamente de cuál dependen.

## 3. Flujo por issue

```bash
git switch main && git pull
git switch -c p2/03-qlearning-taxi        # p<integrante>/<nn>-<descripcion-corta>
# ... trabajar ...
python -m pytest -q                        # si tocaste src/herramientas_rl.py
# Notebook: Kernel → Restart & Run All
git add <tus archivos>
git commit -m "Implementa Q-learning con trazas para Taxi (#12)"
git push -u origin p2/03-qlearning-taxi
gh pr create --fill                        # o desde la web; enlaza "Closes #12"
```

- **Una rama y un PR por issue.** El PR usa la plantilla y marca su checklist.
- Las revisiones no son obligatorias para fusionar (así nadie queda bloqueado), pero se agradecen. Los checks `autoria` y `contratos` sí deben pasar.
- Fusiona tu propio PR con **"Squash and merge"** cuando los checks estén en verde.
- Commits en español, en imperativo y con el número de issue: `Agrega discretización de CartPole (#5)`.

## 4. Autoría: solo los integrantes

El repositorio es público y el historial debe mostrar **solo a los tres integrantes**. Si usas un asistente de IA:

- **Tú** haces los commits y los PRs con tu cuenta. El asistente tiene prohibido hacerlos (ver `AGENTS.md`; en Claude Code además está bloqueado por `.claude/settings.json`).
- Nada de trailers `Co-Authored-By: <IA>` ni textos tipo "Generated with …". El hook `.githooks/commit-msg` los rechaza en tu máquina y el workflow `autoria` los rechaza en el PR.
- En VS Code, `.vscode/settings.json` desactiva el co-autor automático de IA (`git.addAICoAuthor: off`).
- Tu correo de git debe estar asociado a tu cuenta de GitHub (Settings → Emails). Si no, el check `autoria` falla porque no puede saber quién hizo el commit.

```bash
git config user.name  "Tu Nombre"
git config user.email "correo-asociado-a-github@ejemplo.com"
git config core.hooksPath .githooks
```

## 5. Definición de "terminado" para cualquier issue

- [ ] Todos los **criterios de aceptación** de la issue están marcados.
- [ ] Los R-ids de la issue en `contracts/rubrica.json` están cubiertos en la sección correcta del notebook.
- [ ] `python -m pytest -q` pasa (si tocaste `src/herramientas_rl.py`) y los JSON de `configs/` pasan `validar_config` / `validar_experimentos`.
- [ ] El notebook pasa **Restart & Run All** sin errores y con las salidas guardadas.
- [ ] Cada gráfica tiene su celda "📌 Interpretación" con números reales, revisada por ti.
