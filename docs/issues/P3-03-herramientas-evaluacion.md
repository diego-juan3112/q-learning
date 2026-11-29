---
id: P3-03
titulo: "[P3-03] Herramienta de evaluación sin exploración contra un agente aleatorio (4.7)"
milestone: "Integrante 3 · Herramientas, análisis y sustentación"
asignados: [aisc7]
labels: [integrante-3-herramientas, "tipo:implementacion", "seccion:4.7"]
depende_de: []
rids: [R-4.7-a, R-4.7-b, R-4.7-c, R-4.7-d]
---

## 🎯 Objetivo
Implementar la evaluación **justa** de políticas: las mismas semillas para el agente entrenado y el aleatorio, sin exploración, **verificando que Q no cambia**, con todas las métricas que pide el enunciado (incluidas las de Taxi).

## 📚 Qué vas a aprender
- La diferencia práctica entre **entrenar** (modificar Q) y **evaluar** (consultar Q). Lo vas a explicar en el video.
- Diseño de experimentos comparables: semillas compartidas y condiciones iniciales idénticas.
- Cómo demostrar con código que algo no cambió (hash de un arreglo antes y después).

## 📄 Requisitos que cubre
`R-4.7-a` 100+ episodios con las mismas semillas · `R-4.7-b` sin modificar Q · `R-4.7-c` media ± std, éxito y pasos · `R-4.7-d` recogidas y entregas penalizadas, pasos en los exitosos.

## 📂 Archivos
- `src/herramientas_rl.py` → sección 3.
- `tests/test_herramientas.py`

## 🔌 Contratos
- [`contracts/20_api_herramientas.md`](../../contracts/20_api_herramientas.md) §3
- [`contracts/schemas/metricas_evaluacion.schema.json`](../../contracts/schemas/metricas_evaluacion.schema.json)

## 🪜 Pasos sugeridos
1. `politica_greedy(Q)`: `lambda s: int(np.argmax(Q[s]))` (documenta que el empate se resuelve por el primer índice, de forma determinista).
2. `politica_aleatoria(n, semilla)`: con su propio `default_rng`.
3. `evaluar_politica`: por cada semilla, `reset(seed=semilla)`, ejecuta hasta `terminado or truncado` y acumula:
   - recompensa, pasos, banderas y última recompensa;
   - acciones 4 y 5 con r = −10 (recogidas y entregas ilegales).
   Luego construye las métricas según el schema (rango de semillas, `pasos_medios_exitosos` o `None`), y el hash de `Q_vigilada` antes y después (`hashlib.sha256(Q.tobytes())`).
4. `comparar_agentes`: tabla con una columna por agente y filas con nombres legibles.
5. Pruebas con el fixture (Taxi):
   - `validar_metricas` pasa;
   - `q_sin_cambios is True`;
   - dos ejecuciones dan el mismo resultado;
   - el agente aleatorio tiene `q_sin_cambios is None`.

## ✅ Criterios de aceptación
- [ ] Funciones de la sección 3 con las firmas del contrato.
- [ ] Las métricas validan contra el schema.
- [ ] Verificación de Q sin cambios mediante hash.
- [ ] Métricas de Taxi (ilegales, pasos en los exitosos) correctas; en CartPole quedan en 0.
- [ ] Pruebas deterministas en verde.

## 🧪 Cómo verificar
```bash
python -m pytest -q tests/test_herramientas.py
```

## 🔗 Dependencias
Ninguna.

## 🤖 Notas para la IA acompañante
Prueba también con CartPole y una discretización trivial (por ejemplo, solo el signo del ángulo) para asegurar que la función es agnóstica al entorno. Nunca explores ni actualices Q dentro de `evaluar_politica`.
