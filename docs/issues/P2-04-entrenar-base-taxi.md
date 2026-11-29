---
id: P2-04
titulo: "[P2-04] Entrenar la configuración base de Taxi y alcanzar ≥ 95 % de éxito (§5)"
milestone: "Integrante 2 · Taxi-v4"
asignados: [diego-juan3112]
labels: [integrante-2-taxi, "tipo:implementacion", "seccion:4.3", "seccion:4.7"]
depende_de: []
rids: [R-4.3-c, R-4.7-e]
---

## 🎯 Objetivo
Entrenar la configuración **base** de Taxi hasta lograr un agente con ≥ 95 % de éxito y recompensa media positiva, guardar los resultados con el formato del contrato y documentar el ajuste.

## 📚 Qué vas a aprender
- A diagnosticar con el historial: ¿cuándo dejan de aparecer las acciones ilegales? ¿cuándo se estabilizan los pasos?
- Cuántos episodios necesita un problema de 500 estados × 6 acciones y por qué.
- A separar el desempeño **con** exploración (historial) del desempeño **sin** exploración (evaluación greedy).

## 📄 Requisitos que cubre
`R-4.3-c` ciclo de entrenamiento ejecutado · `R-4.7-e` criterio de desempeño.

## 📂 Archivos
- `notebooks/Qlearning_Taxi.ipynb` → §5.
- `configs/taxi_base.json`
- `resultados/taxi/base.*`

## 🔌 Contratos
- [`contracts/50_resultados.md`](../../contracts/50_resultados.md)

## 🪜 Pasos sugeridos
1. Entrena y revisa la media de los últimos 100 episodios, la tasa de éxito y las acciones ilegales.
2. Haz una evaluación rápida greedy (20–30 episodios) para estimar el desempeño real.
3. Ajusta **un** factor por intento si hace falta y anota la bitácora.
4. Fija `configs/taxi_base.json` y vuelve a entrenar desde cero (reproducible).
5. `guardar_resultado(res, "../resultados/taxi", "base")`.
6. Resume: tiempo de entrenamiento, media de los últimos 100 episodios, éxito y acciones ilegales.

## ✅ Criterios de aceptación
- [ ] `configs/taxi_base.json` final, validado.
- [ ] Entrenamiento reproducible.
- [ ] Bitácora con al menos 2 intentos (aunque el primero funcione, prueba una alternativa y compárala).
- [ ] `resultados/taxi/base.*` guardados y pequeños.
- [ ] Estimación greedy comparada con el criterio (≥ 95 % y media > 0).

## 🧪 Cómo verificar
```python
r2 = cargar_resultado("../resultados/taxi", "base")
validar_trazas(r2.trazas); validar_historial(r2.historial)
```

## 🔗 Dependencias
Ninguna.

## 🤖 Notas para la IA acompañante
Taxi suele resolverse con unos pocos miles de episodios. Si el estudiante consigue 100 % enseguida, anímalo igual a documentar el porqué y a dejar la comparación para {{P2-07}}.
