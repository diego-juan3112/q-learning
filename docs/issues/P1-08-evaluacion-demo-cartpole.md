---
id: P1-08
titulo: "[P1-08] Evaluar contra un agente aleatorio y demostrar el agente de CartPole (§9–§10 · 4.7–4.8)"
milestone: "Integrante 1 · CartPole-v1"
asignados: [SilvaG35083]
labels: [integrante-1-cartpole, "tipo:analisis", "seccion:4.7", "seccion:4.8", sincronizacion]
depende_de: [P3-06]
rids: [R-4.7-a, R-4.7-b, R-4.7-c, R-4.7-e, R-4.8-a, R-4.8-b]
---

## 🎯 Objetivo
Medir de forma justa qué tan bueno es el agente entrenado frente a uno aleatorio (100 episodios, mismas semillas, sin explorar ni modificar Q), dar un veredicto contra el criterio ≥ 475 y **mostrar** al agente en acción con render y el seguimiento de sus decisiones.

## 📚 Qué vas a aprender
- La diferencia entre **entrenamiento** (Q se modifica y se explora) y **evaluación** (Q solo se consulta con argmax). Esta distinción es obligatoria en el video (R-5-c).
- Cómo hacer una comparación justa: mismas semillas y condiciones iniciales para ambos agentes.
- Cómo leer la "mente" del agente: en cada paso, Q(s,←) vs Q(s,→) decide la acción.

## 📄 Requisitos que cubre
`R-4.7-a` 100+ episodios con semillas nuevas y compartidas · `R-4.7-b` sin actualizar Q ni explorar · `R-4.7-c` recompensa media ± std, éxito y pasos · `R-4.7-e` criterio ≥ 475 o análisis de causas · `R-4.8-a` 3 episodios con render y semillas fijas, sin descartar fallidos · `R-4.8-b` seguimiento de estado, Q, acción y recompensa.

## 📂 Archivos
- `notebooks/Qlearning_CartPole.ipynb` → §9 y §10.
- `resultados/cartpole/evaluacion.metricas.json`, `resultados/cartpole/hallazgos.md`.

## 🔌 Contratos
- [`contracts/20_api_herramientas.md`](../../contracts/20_api_herramientas.md) §3 y §5
- [`contracts/00_convenciones.md`](../../contracts/00_convenciones.md) (semillas de evaluación y demostración, definición de éxito)
- [`contracts/50_resultados.md`](../../contracts/50_resultados.md) (formato de `hallazgos.md`)

## 🪜 Pasos sugeridos
1. `semillas = range(10_000, 10_100)`.
2. `m_q, det_q = evaluar_politica(crear_env, politica_greedy(Q), semillas, discretizar, es_exito_cartpole, "q_learning", Q_vigilada=Q)`.
3. `m_a, det_a = evaluar_politica(crear_env, politica_aleatoria(2, 0), semillas, discretizar, es_exito_cartpole, "aleatorio")`.
4. `validar_metricas(m_q); validar_metricas(m_a)` y `comparar_agentes([m_q, m_a])`. Guarda el JSON `{"q_learning": m_q, "aleatorio": m_a}`.
5. **Veredicto:** ¿media ≥ 475? Si no, enumera las causas y respáldalas con §8 (discretización, episodios, estados poco visitados, etc.).
6. `demostrar_episodios(lambda: gym.make("CartPole-v1", render_mode="rgb_array"), Q, discretizar, [2026, 2027, 2028], nombres, es_exito=es_exito_cartpole)`. Muestra los 3 GIF con su semilla y su resultado (también los fallidos).
7. Muestra la tabla `seguimiento` de un episodio (primeros ~15 pasos y los últimos) y coméntala: ¿la acción elegida es siempre la de mayor Q?
8. Escribe `resultados/cartpole/hallazgos.md` (lo usa {{P3-07}} para las preguntas de análisis).

## ✅ Criterios de aceptación
- [ ] 100 episodios por agente con las **mismas** semillas 10000–10099, y `q_sin_cambios = True` impreso.
- [ ] Tabla comparativa: recompensa media ± std, tasa de éxito y pasos medios.
- [ ] Veredicto explícito contra ≥ 475 (o causas respaldadas por experimentos).
- [ ] 3 episodios renderizados con semillas fijadas de antemano; no se descartó ninguno.
- [ ] Tabla de seguimiento (estado, Q(←), Q(→), acción, recompensa) comentada.
- [ ] `evaluacion.metricas.json` y `hallazgos.md` guardados en `resultados/cartpole/`.

## 🧪 Cómo verificar
`validar_metricas` pasa para ambos agentes. Reejecutar la evaluación da exactamente los mismos números (determinismo).

## 🔗 Dependencias
**{{P3-06}} (`herramientas-v1`)**. Avisa en {{P3-07}} cuando subas `hallazgos.md`.

## 🤖 Notas para la IA acompañante
Recuerda al estudiante el discurso para el video: *"en la evaluación Q no cambia: solo consultamos argmax"*, demostrado con `q_sin_cambios = True`. Los GIF no se guardan en `resultados/`: viven en el notebook.
