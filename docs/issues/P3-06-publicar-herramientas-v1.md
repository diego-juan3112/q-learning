---
id: P3-06
titulo: "[P3-06] Publicar herramientas-v1 (punto de sincronización para P1 y P2)"
milestone: "Integrante 3 · Herramientas, análisis y sustentación"
asignados: [aisc7]
labels: [integrante-3-herramientas, "tipo:integracion", sincronizacion]
depende_de: [P3-01, P3-02, P3-03, P3-05, P3-04]
rids: [R-4.4-a, R-4.5-a, R-4.6-b, R-4.7-c, R-4.8-b]
---

## 🎯 Objetivo
Dejar `src/herramientas_rl.py` **completo, probado y documentado** en `main`, marcarlo con el tag `herramientas-v1` y avisar a P1 y P2: esto **desbloquea** sus issues {{P1-06}}, {{P1-07}}, {{P1-08}}, {{P2-06}}, {{P2-07}} y {{P2-08}}.

> Es uno de los dos únicos puntos donde otros esperan por ti. Prioriza llegar aquí pronto: si hace falta, publica primero lo más usado (sección 1 y 2) como `herramientas-v1` y deja la demo para una `v1.1`, avisando en los comentarios.

## 📚 Qué vas a aprender
- Versionado semántico y tags de git como "contrato publicado".
- Escribir documentación de uso para otras personas (y para sus asistentes de IA).

## 📄 Requisitos que cubre
Habilita los R-ids de las secciones 4.4–4.8 en ambos notebooks.

## 📂 Archivos
- `src/herramientas_rl.py` (ninguna función con `NotImplementedError`).
- `tests/test_herramientas.py`
- `notebooks/laboratorio/P3_demo_herramientas.ipynb`: ejemplo de uso de **todas** las funciones con el fixture (sirve de guía para P1 y P2).

## 🔌 Contratos
- [`contracts/20_api_herramientas.md`](../../contracts/20_api_herramientas.md) → "Versionado"

## 🪜 Pasos sugeridos
1. `python -m pytest -q` en verde y `grep NotImplementedError src/herramientas_rl.py` sin resultados.
2. Notebook de demostración ejecutado (todas las funciones, con el fixture de Taxi y un ejemplo mínimo de CartPole).
3. PR a `main` → *squash and merge*.
4. **Tú** creas el tag (no la IA): `git switch main && git pull && git tag -a herramientas-v1 -m "Herramientas comunes v1" && git push origin herramientas-v1`.
5. Comenta en cada issue que se desbloquea: *"herramientas-v1 publicada: actualiza tu rama con `git pull origin main` (o `git merge main`). Ejemplos en notebooks/laboratorio/P3_demo_herramientas.ipynb"*.

## ✅ Criterios de aceptación
- [ ] Ninguna función con `NotImplementedError`; las firmas coinciden con el contrato 20.
- [ ] `pytest` en verde en el CI (check `contratos`).
- [ ] Notebook de ejemplo ejecutado en `notebooks/laboratorio/`.
- [ ] Tag `herramientas-v1` en GitHub.
- [ ] Comentario de aviso en las 6 issues desbloqueadas.

## 🧪 Cómo verificar
```bash
git ls-remote --tags origin herramientas-v1
python -m pytest -q
```

## 🔗 Dependencias
Tus propias issues {{P3-01}}, {{P3-02}}, {{P3-03}}, {{P3-04}} y {{P3-05}}.

## 🤖 Notas para la IA acompañante
**No** crees el tag ni hagas push: lo hace el estudiante. Revisa que cada firma pública coincide exactamente con `contracts/20_api_herramientas.md`; cualquier diferencia rompe a P1 y P2.
