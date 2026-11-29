---
id: P2-08
titulo: "[P2-08] Evaluar contra un agente aleatorio y demostrar el agente de Taxi (§9–§10 · 4.7–4.8)"
milestone: "Integrante 2 · Taxi-v4"
asignados: [diego-juan3112]
labels: [integrante-2-taxi, "tipo:analisis", "seccion:4.7", "seccion:4.8", sincronizacion]
depende_de: [P3-06]
rids: [R-4.7-a, R-4.7-b, R-4.7-c, R-4.7-d, R-4.7-e, R-4.8-a, R-4.8-b]
---

## 🎯 Objetivo
Comparar de forma justa el agente entrenado con uno aleatorio (100 episodios, mismas semillas, sin explorar ni modificar Q), incluidas las métricas propias de Taxi, dar un veredicto contra el criterio (≥ 95 % y media > 0) y **demostrar** al agente con render y el seguimiento de sus decisiones.

## 📚 Qué vas a aprender
- **Entrenamiento** (Q cambia y se explora) vs **evaluación** (Q solo se consulta): la distinción obligatoria del video (R-5-c).
- Métricas de eficiencia: pasos medios en los episodios exitosos y acciones ilegales.
- Cómo leer la decisión del agente en cada paso a partir de las 6 entradas de Q.

## 📄 Requisitos que cubre
`R-4.7-a`, `R-4.7-b`, `R-4.7-c`, `R-4.7-d` (recogidas y entregas penalizadas, pasos en los exitosos), `R-4.7-e`, `R-4.8-a`, `R-4.8-b`.

## 📂 Archivos
- `notebooks/Qlearning_Taxi.ipynb` → §9 y §10.
- `resultados/taxi/evaluacion.metricas.json`, `resultados/taxi/hallazgos.md`.

## 🔌 Contratos
- [`contracts/20_api_herramientas.md`](../../contracts/20_api_herramientas.md) §3 y §5
- [`contracts/00_convenciones.md`](../../contracts/00_convenciones.md) (semillas y éxito)
- [`contracts/50_resultados.md`](../../contracts/50_resultados.md) (`hallazgos.md`)

## 🪜 Pasos sugeridos
1. `semillas = range(10_000, 10_100)` y `es_exito_taxi = lambda ep: ep["terminado"] and ep["ultima_recompensa"] == 20`.
2. Evalúa el agente greedy (`Q_vigilada=Q`) y el aleatorio con las mismas semillas; `validar_metricas` para ambos; `comparar_agentes`.
3. Asegúrate de que la tabla muestra las **recogidas y entregas penalizadas** y los **pasos medios en los exitosos**.
4. Veredicto: ¿éxito ≥ 95 % y recompensa media > 0? Si no, causas respaldadas por §8.
5. `demostrar_episodios(lambda: gym.make("Taxi-v4", render_mode="rgb_array"), Q, int, [2026, 2027, 2028], NOMBRES_ACCIONES, es_exito=es_exito_taxi)` → 3 GIF con su semilla y su resultado.
6. Seguimiento de un episodio: agrega una columna con el estado **decodificado** (fila, col, pasajero, destino) y comenta cada decisión clave (cuándo recoge y cuándo deja).
7. Escribe `resultados/taxi/hallazgos.md` y avisa en {{P3-07}}.

## ✅ Criterios de aceptación
- [ ] 100 episodios por agente con las semillas 10000–10099 y `q_sin_cambios = True`.
- [ ] Tabla con recompensa media ± std, tasa de éxito, pasos medios, pasos medios en los exitosos y recogidas y entregas penalizadas.
- [ ] Veredicto explícito contra el criterio.
- [ ] 3 episodios renderizados con semillas fijadas, sin descartar ninguno.
- [ ] Tabla de seguimiento con el estado decodificado, Q de las 6 acciones, la acción y la recompensa, comentada.
- [ ] `evaluacion.metricas.json` y `hallazgos.md` guardados.

## 🧪 Cómo verificar
`validar_metricas` pasa para ambos agentes; reejecutar da los mismos números.

## 🔗 Dependencias
**{{P3-06}} (`herramientas-v1`)**.

## 🤖 Notas para la IA acompañante
Recuerda al estudiante la frase del video: *"en la evaluación Q no cambia; solo consultamos argmax"*, con `q_sin_cambios = True` como evidencia. Los GIF no se guardan en `resultados/`.
