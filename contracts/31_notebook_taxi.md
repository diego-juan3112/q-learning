# 31 · Estructura de `notebooks/Qlearning_Taxi.ipynb`

**Dueño:** Integrante 2 (`diego-juan3112`). Nadie más edita este archivo, salvo una excepción: al final, el Integrante 3 rellena **solo** la celda Markdown de la sección 12 (preguntas).

El esqueleto ya existe con estas secciones (encabezados `##`). Cada encabezado trae un comentario oculto con los R-ids que cubre y la issue que lo completa. **No cambies el orden ni los títulos.**

| § | Título exacto | R-ids | Issue | Contenido mínimo |
|---|---|---|---|---|
| 0 | `# Q-learning tabular en Taxi-v4` | R-7-b | P2-09 | Integrantes, objetivo en 3 líneas y tabla de contenido. |
| 1 | `## 1. Configuración e importaciones` | R-7-d | P2-00, P2-09 | Imports, versiones (`gym.__version__` ≥ 1.3), semillas, carga de `contratos` y `herramientas_rl`. |
| 2 | `## 2. Exploración y comprensión del entorno` | R-4.1-a…e | P2-01 | Objetivo; mapa 5×5 con las 4 ubicaciones R, G, Y, B; 500 estados y 6 acciones con nombres; recompensas −1 / +20 / −10; `action_mask` en `info`; terminación (entrega correcta) y truncamiento (200 pasos); render `ansi` y `rgb_array`; 4–6 acciones manuales (incluida una recogida ilegal) explicadas. |
| 3 | `## 3. Representación del espacio de estados: codificación` | R-4.2-taxi, R-4.1-d | P2-02 | Fórmula `((fila_taxi * 5 + col_taxi) * 5 + ubic_pasajero) * 4 + destino`; verificación con `env.unwrapped.encode/decode` en varios estados; tabla de significados (pasajero 0–3 = R, G, Y, B, 4 = en el taxi); cuántos estados son alcanzables y por qué la Q es 500 × 6. |
| 4 | `## 4. Implementación de Q-learning` | R-4.3-a, R-4.3-c | P2-03 | `entrenar_qlearning` según el contrato 10, con columnas extra `recogidas_ilegales` y `entregas_ilegales` en el historial. |
| 5 | `## 5. Entrenamiento de la configuración base` | R-4.3-b, R-4.7-e | P2-03, P2-04 | Tabla de hiperparámetros con su justificación; entrenamiento; guardado en `resultados/taxi/`. |
| 6 | `## 6. Seguimiento y análisis de la tabla Q` | R-4.4-a…f | P2-05 | ≥3 actualizaciones reales: un movimiento normal (−1), una acción ilegal (−10) y una entrega (+20, terminal). Estados representativos (por ejemplo, taxi junto al pasajero, con el pasajero a bordo junto al destino, y lejos del destino) y su evolución; propagación desde la entrega hacia atrás; relación con el comportamiento. |
| 7 | `## 7. Visualización y análisis del desempeño` | R-4.5-a…d | P2-06 | Recompensa con media móvil, evolución de Q de un estado y pasos por episodio (también **solo los exitosos**), cada una con "📌 Interpretación". Explicar por qué en Taxi reducir los pasos en los episodios exitosos indica eficiencia. |
| 8 | `## 8. Experimentación con hiperparámetros` | R-4.6-a, R-4.6-b | P2-07 | Base + ≥2 variantes (`configs/taxi_experimentos.json`); comparación y resumen. |
| 9 | `## 9. Evaluación del agente entrenado` | R-4.7-a…e | P2-08 | Q-learning vs aleatorio, 100 episodios, semillas 10000–10099; recompensa media ± std, tasa de éxito, pasos medios, **recogidas y entregas penalizadas**, **pasos medios en los exitosos**; veredicto contra el criterio ≥ 95 % de éxito y media > 0. |
| 10 | `## 10. Demostración del comportamiento aprendido` | R-4.8-a, R-4.8-b | P2-08 | 3 episodios con semillas fijas en GIF (o `ansi` paso a paso); seguimiento de uno con el estado decodificado, Q de las 6 acciones, acción y recompensa. |
| 11 | `## 11. Conclusiones` | R-7-e | P2-09 | Qué aprendió, cómo lo aprendió, cómo lo representa y cómo decide; entrenamiento (modifica Q) vs evaluación (consulta Q). |
| 12 | `## 12. Preguntas de análisis` | R-6-1…8 | P3-07 | Rellena el Integrante 3 a partir de `docs/analisis/preguntas.md`. |

## Detalles de Taxi que deben aparecer

- `env.unwrapped.decode(s)` devuelve `(fila_taxi, col_taxi, ubic_pasajero, destino)`.
- 500 = 25 posiciones × 5 ubicaciones del pasajero × 4 destinos. No todos son alcanzables al inicio de un episodio, porque el pasajero nunca empieza en su destino. Explicarlo.
- Moverse contra una pared es un **no-op** que cuesta −1. `info["action_mask"]` lo indica (solo se usa para el análisis: el agente **no** necesita la máscara).

## Criterios de "notebook terminado" (P2-09)

- [ ] Restart & Run All sin errores; todas las salidas visibles.
- [ ] Ninguna celda `TODO` pendiente salvo §12.
- [ ] Cada gráfica tiene su "📌 Interpretación" con números reales.
- [ ] Imports reemplazados por `%load ../src/contratos.py` y `%load ../src/herramientas_rl.py`.
- [ ] Todos los R-ids de Taxi en `contracts/rubrica.json` están cubiertos.
