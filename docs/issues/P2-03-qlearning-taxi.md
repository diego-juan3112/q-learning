---
id: P2-03
titulo: "[P2-03] Implementar Q-learning ε-greedy con trazas e instantáneas para Taxi (§4 · 4.3)"
milestone: "Integrante 2 · Taxi-v4"
asignados: [diego-juan3112]
labels: [integrante-2-taxi, "tipo:implementacion", "seccion:4.3"]
depende_de: []
rids: [R-4.3-a, R-4.3-b, R-4.3-c, R-4.4-b]
---

## 🎯 Objetivo
Escribir **tu propia** función `entrenar_qlearning` según el contrato 10, que además registre en el historial las **recogidas y entregas ilegales** por episodio, y documentar en §4–§5 qué hace cada línea y por qué elegiste α, γ, ε y el número de episodios.

## 📚 Qué vas a aprender
- La regla de Q-learning: objetivo TD, error TD y la corrección con α.
- Exploración vs explotación con ε-greedy y su decaimiento.
- Por qué la entrega (+20) es **terminal** (futuro = 0) y el límite de 200 pasos es **truncamiento** (futuro ≠ 0).
- Cómo las penalizaciones −10 enseñan a **no** recoger o dejar en lugares incorrectos.

## 📄 Requisitos que cubre
`R-4.3-a` Q-learning con ε-greedy · `R-4.3-b` justificar α, γ y episodios · `R-4.3-c` ciclo de entrenamiento · `R-4.4-b` instantáneas (almacenarlas).

## 📂 Archivos
- `notebooks/Qlearning_Taxi.ipynb` → §4 y la tabla de hiperparámetros de §5.
- `configs/taxi_base.json`.

## 🔌 Contratos
- [`contracts/10_api_entrenamiento.md`](../../contracts/10_api_entrenamiento.md): **léelo completo**.
- [`contracts/schemas/registro_traza.schema.json`](../../contracts/schemas/registro_traza.schema.json), [`fila_historial.schema.json`](../../contracts/schemas/fila_historial.schema.json)

## 🪜 Pasos sugeridos
1. Firma del contrato con `codificar_estado = lambda obs: int(obs)` y `n_estados = 500`.
2. ε-greedy con empate aleatorio (`rng.choice` sobre los argmax).
3. Actualización guardando antes `q_anterior`, `max_q_siguiente` y `q_fila_anterior` para la traza.
4. En el historial: `recogidas_ilegales` (acción 4 con r = −10) y `entregas_ilegales` (acción 5 con r = −10); `exito = terminado and r_final == 20`.
5. Corrida corta (por ejemplo, 300 episodios) y `validar_trazas`, `validar_historial`.
6. Celda Markdown que explique la actualización línea por línea con un ejemplo numérico **inventado** (el real va en {{P2-05}}).
7. Tabla de hiperparámetros con su justificación en §5.

## ✅ Criterios de aceptación
- [ ] `entrenar_qlearning(...)` devuelve un `ResultadoEntrenamiento` con Q `(500, 6)`.
- [ ] El historial incluye `recogidas_ilegales` y `entregas_ilegales`.
- [ ] `validar_trazas` y `validar_historial` pasan.
- [ ] `terminado` anula el futuro y `truncado` no (comentado en el código).
- [ ] Instantáneas en el primer y el último episodio más ≥3 intermedios.
- [ ] Tabla de hiperparámetros justificada y explicación línea por línea.

## 🧪 Cómo verificar
```python
res = entrenar_qlearning(lambda: gym.make("Taxi-v4"), {**config, "episodios": 300, "episodios_traza": [1, 300], "episodios_instantanea": [1, 150, 300]}, lambda o: int(o), 500)
validar_trazas(res.trazas); validar_historial(res.historial)
```

## 🔗 Dependencias
Ninguna.

## 🤖 Notas para la IA acompañante
Puedes escribir la función completa, pero explica cada bloque y relaciónalo con la diapositiva de la regla de actualización. Un solo `np.random.default_rng(semilla)`; nada de `np.random` global.
