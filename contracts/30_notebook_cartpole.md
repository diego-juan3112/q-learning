# 30 · Estructura de `notebooks/Qlearning_CartPole.ipynb`

**Dueño:** Integrante 1 (`SilvaG35083`). Nadie más edita este archivo, salvo una excepción: al final, el Integrante 3 rellena **solo** la celda Markdown de la sección 12 (preguntas).

El esqueleto ya existe con estas secciones (encabezados `##`). Cada encabezado trae un comentario oculto con los R-ids que cubre y la issue que lo completa. **No cambies el orden ni los títulos.** Dentro de cada sección agrega las celdas que necesites.

| § | Título exacto | R-ids | Issue | Contenido mínimo |
|---|---|---|---|---|
| 0 | `# Q-learning tabular en CartPole-v1` | R-7-a | P1-09 | Integrantes, objetivo en 3 líneas y tabla de contenido. |
| 1 | `## 1. Configuración e importaciones` | R-7-d | P1-00, P1-09 | Imports, versiones (`gym.__version__`), semillas globales, carga de `contratos` y `herramientas_rl`. |
| 2 | `## 2. Exploración y comprensión del entorno` | R-4.1-a…e | P1-01 | Objetivo; `observation_space` (4 variables, límites, unidades); `action_space`; +1 por paso; terminación (`\|θ\| > 12°`, `\|x\| > 2,4`) y truncamiento (500); render `rgb_array` del estado inicial; 3–5 acciones manuales con su efecto explicado; estructura de Q (se completa en §3). |
| 3 | `## 3. Representación del espacio de estados: discretización` | R-4.2-cp-a…d, R-4.1-d | P1-02 | Rollouts aleatorios para estimar rangos (histogramas); constantes `BINS` y `LIMITES` justificadas variable por variable; `discretizar(obs) -> int`; tamaño de Q = `prod(BINS) × 2` y comparación con 2–3 alternativas; ejemplo paso a paso de observación → tupla de bins → entero. |
| 4 | `## 4. Implementación de Q-learning` | R-4.3-a, R-4.3-c | P1-03 | `entrenar_qlearning` según el contrato 10, con ε-greedy, registro de trazas e instantáneas. Una celda Markdown que explique cada línea de la actualización. |
| 5 | `## 5. Entrenamiento de la configuración base` | R-4.3-b, R-4.7-e | P1-03, P1-04 | Tabla de hiperparámetros con su **justificación** (α, γ, episodios, ε); entrenamiento; guardado en `resultados/cartpole/`; resumen numérico. |
| 6 | `## 6. Seguimiento y análisis de la tabla Q` | R-4.4-a…f | P1-05 | ≥3 actualizaciones reales (`tabla_actualizaciones` + `explicar_actualizacion`), al menos una terminal; estados representativos (por ejemplo, barra centrada, barra cayendo a la derecha y a la izquierda) con su evolución en las instantáneas; cambio de la acción preferida; efecto de la terminación (futuro = 0); relación con el comportamiento. |
| 7 | `## 7. Visualización y análisis del desempeño` | R-4.5-a…d | P1-06 | Recompensa con media móvil, evolución de Q de un estado y pasos por episodio, cada una seguida de "📌 Interpretación". Explicar que aquí recompensa = pasos y por qué es deseable que los pasos **aumenten**. |
| 8 | `## 8. Experimentación con hiperparámetros` | R-4.6-a, R-4.6-b | P1-07 | Base + ≥2 variantes con un cambio cada una (`configs/cartpole_experimentos.json`); `comparar_experimentos`; `resumen_experimentos`; interpretación de velocidad, estabilidad y resultado final. |
| 9 | `## 9. Evaluación del agente entrenado` | R-4.7-a…c, R-4.7-e | P1-08 | Q-learning vs aleatorio, 100 episodios, semillas 10000–10099, `q_sin_cambios = True`; tabla de recompensa media ± std, tasa de éxito y pasos medios; veredicto contra el criterio ≥ 475 (o análisis de causas respaldado en §8). |
| 10 | `## 10. Demostración del comportamiento aprendido` | R-4.8-a, R-4.8-b | P1-08 | 3 episodios con semillas fijas (sin descartar fallidos) en GIF; tabla de seguimiento de uno de ellos (estado, Q(←), Q(→), acción, recompensa). |
| 11 | `## 11. Conclusiones` | R-7-e | P1-09 | Qué aprendió el agente, cómo lo aprendió, cómo lo representa (Q discretizada) y cómo decide (argmax sin modificar Q). Cómo se modifica Q en el entrenamiento y cómo se consulta en la evaluación (R-5-c). |
| 12 | `## 12. Preguntas de análisis` | R-6-1…8 | P3-07 | Rellena el Integrante 3 a partir de `docs/analisis/preguntas.md`. |

## Decisiones de diseño que deben quedar justificadas en §3

- **Límites** de las velocidades: no están acotados en `observation_space` (aparecen como ±inf o enormes), así que se estiman con percentiles (por ejemplo 1 % y 99 %) de rollouts. Los valores fuera de rango se recortan con `np.clip`.
- **Divisiones:** más bins dan más precisión pero una Q más grande, más estados sin visitar y un aprendizaje más lento. Normalmente el ángulo y la velocidad angular necesitan **más** bins que la posición y la velocidad del carro.
- **Conversión:** `np.digitize(valor, bordes_internos)` devuelve el índice de cada variable, y `np.ravel_multi_index(tupla, BINS)` el entero final.

```python
BINS = (n_x, n_v, n_theta, n_omega)            # ejemplo, no obligatorio
LIMITES = [(-2.4, 2.4), (v_min, v_max), (-0.2095, 0.2095), (w_min, w_max)]

def discretizar(obs) -> int:
    """Observación continua (4,) -> entero en [0, prod(BINS))."""
```

## Criterios de "notebook terminado" (P1-09)

- [ ] Restart & Run All sin errores; todas las salidas visibles.
- [ ] Ninguna celda `TODO` pendiente salvo §12 (la rellena P3).
- [ ] Cada gráfica tiene su "📌 Interpretación" con números reales.
- [ ] La celda de imports se reemplazó por `%load ../src/contratos.py` y `%load ../src/herramientas_rl.py`.
- [ ] Todos los R-ids de CartPole en `contracts/rubrica.json` están cubiertos.
