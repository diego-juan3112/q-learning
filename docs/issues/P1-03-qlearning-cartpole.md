---
id: P1-03
titulo: "[P1-03] Implementar Q-learning ε-greedy con trazas e instantáneas para CartPole (§4 · 4.3)"
milestone: "Integrante 1 · CartPole-v1"
asignados: [SilvaG35083]
labels: [integrante-1-cartpole, "tipo:implementacion", "seccion:4.3"]
depende_de: []
rids: [R-4.3-a, R-4.3-b, R-4.3-c, R-4.4-b]
---

## 🎯 Objetivo
Escribir **tu propia** función `entrenar_qlearning` que cumpla el contrato 10: actualiza Q con la regla de Q-learning, explora con ε-greedy, registra trazas de algunos episodios y guarda instantáneas de Q. Además, documentar en §4–§5 qué hace cada línea y por qué elegiste α, γ, ε y el número de episodios.

## 📚 Qué vas a aprender
- La regla `Q(s,a) ← Q(s,a) + α [r + γ maxₐ′ Q(s′,a′) − Q(s,a)]`: qué es el **objetivo TD**, el **error TD** y por qué se corrige solo una fracción α.
- **Exploración vs explotación**: por qué ε empieza alto y decae, y por qué durante el entrenamiento no siempre se elige la mejor acción (pregunta 4 de la sección 6).
- Por qué `terminado` anula el término futuro y `truncado` **no** (en CartPole llegar a 500 pasos *no* es caer).
- Reproducibilidad: un solo `np.random.default_rng(semilla)` y `reset(seed=semilla + episodio)`.

## 📄 Requisitos que cubre
`R-4.3-a` Q-learning con ε-greedy · `R-4.3-b` justificar α, γ y episodios · `R-4.3-c` ciclo de entrenamiento · `R-4.4-b` instantáneas (la parte de almacenarlas).

## 📂 Archivos
- `notebooks/Qlearning_CartPole.ipynb` → §4 y la tabla de hiperparámetros de §5.
- `configs/cartpole_base.json`.

## 🔌 Contratos
- [`contracts/10_api_entrenamiento.md`](../../contracts/10_api_entrenamiento.md): **léelo completo**. Contiene la firma, el pseudocódigo y los campos de traza e historial.
- [`contracts/schemas/registro_traza.schema.json`](../../contracts/schemas/registro_traza.schema.json) y [`fila_historial.schema.json`](../../contracts/schemas/fila_historial.schema.json)
- Referencia de clase: `entrenar_qlearning` del notebook de FrozenLake (misma idea, otro entorno).

## 🪜 Pasos sugeridos
1. Copia la firma del contrato y devuelve un `ResultadoEntrenamiento` (importado de `contratos`).
2. Implementa la selección ε-greedy con empate aleatorio: `np.flatnonzero(Q[s] == Q[s].max())` + `rng.choice`.
3. Implementa la actualización **guardando antes** `q_anterior`, `max_q_siguiente` y `q_fila_anterior` para la traza.
4. Si usas decaimiento de α (`alpha_minimo`, `decaimiento_alpha`), aplícalo por episodio y regístralo en la traza y en el historial.
5. Registra el historial: `exito = pasos >= 500 and not terminado`.
6. Haz una corrida corta (por ejemplo, 300 episodios) y **valida**: `validar_trazas(res.trazas)`, `validar_historial(res.historial)`.
7. Celda Markdown que explique la actualización línea por línea con un ejemplo numérico **inventado** (el real va en {{P1-05}}).
8. Tabla de hiperparámetros en §5: valor y justificación (γ alto porque importa sobrevivir mucho tiempo, α y su decaimiento, ε y su decaimiento, episodios).

## ✅ Criterios de aceptación
- [ ] `entrenar_qlearning(crear_env, config, discretizar, N_ESTADOS)` devuelve un `ResultadoEntrenamiento` con Q `(N_ESTADOS, 2)`.
- [ ] `validar_trazas` y `validar_historial` pasan en una corrida corta.
- [ ] `terminado` anula el futuro y `truncado` no (hay un comentario en el código que lo explica).
- [ ] Hay instantáneas en el primer y el último episodio más al menos 3 intermedios.
- [ ] Tabla de hiperparámetros con justificación (α, γ, ε inicial/mínimo/decaimiento, episodios).
- [ ] Explicación línea por línea de la actualización en Markdown.

## 🧪 Cómo verificar
```python
res = entrenar_qlearning(lambda: gym.make("CartPole-v1"), {**config, "episodios": 300, "episodios_traza": [1, 300], "episodios_instantanea": [1, 150, 300]}, discretizar, N_ESTADOS)
validar_trazas(res.trazas); validar_historial(res.historial)
res.historial.tail()
```

## 🔗 Dependencias
Ninguna. Usa tu `discretizar` de {{P1-02}}.

## 🤖 Notas para la IA acompañante
Puedes escribir la función completa, pero explica cada bloque y relaciónalo con la diapositiva "La regla de actualización Q-learning". Verifica con `validar_trazas`: si falla, la aritmética está mal. No uses `np.random` global. No registres trazas de **todos** los pasos (en CartPole serían millones).
