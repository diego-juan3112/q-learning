---
id: P2-02
titulo: "[P2-02] Analizar la codificación de estados de Taxi-v4 (§3 · 4.2)"
milestone: "Integrante 2 · Taxi-v4"
asignados: [diego-juan3112]
labels: [integrante-2-taxi, "tipo:analisis", "seccion:4.2"]
depende_de: []
rids: [R-4.2-taxi, R-4.1-d]
---

## 🎯 Objetivo
Explicar y **verificar** cómo un solo entero entre 0 y 499 codifica la posición del taxi, la ubicación del pasajero y el destino, y por qué la tabla Q tiene forma 500 × 6.

## 📚 Qué vas a aprender
- La codificación de un estado compuesto en un entero (como un número en base mixta): `((fila*5 + col)*5 + pasajero)*4 + destino`.
- La diferencia entre estados **posibles** (500) y estados **alcanzables** al inicio de un episodio.
- Por qué en Taxi no hace falta discretizar, y en qué se diferencia de CartPole (pregunta 1 de la sección 6).

## 📄 Requisitos que cubre
`R-4.2-taxi` codificación de estados · `R-4.1-d` dimensiones de Q.

## 📂 Archivos
- `notebooks/Qlearning_Taxi.ipynb` → §3.
- `configs/taxi_base.json` (créalo a partir de `configs/plantilla_taxi.config.json`).

## 🔌 Contratos
- [`contracts/31_notebook_taxi.md`](../../contracts/31_notebook_taxi.md) (fila §3 y "Detalles de Taxi")

## 🪜 Pasos sugeridos
1. Escribe la fórmula y su **inversa** a mano (`divmod` sucesivos) en funciones `codificar(fila, col, pas, dest)` y `decodificar(s)`.
2. Compara tus funciones con `env.unwrapped.encode(...)` y `list(env.unwrapped.decode(s))` para **todos** los `s` de 0 a 499 (`assert`).
3. Tabla de significados: pasajero 0–3 = R, G, Y, B y 4 = dentro del taxi; destino 0–3 = R, G, Y, B. Incluye las coordenadas de R, G, Y, B (`env.unwrapped.locs`).
4. Muestra 3 estados de ejemplo con su render `ansi` y su decodificación.
5. Cuenta cuántos estados pueden aparecer en `reset()` (muestrea muchas semillas) y explica por qué no son 500 (el pasajero nunca empieza en su destino ni dentro del taxi).
6. Explica la forma de Q: 500 estados × 6 acciones = 3000 valores. Compárala con la Q de CartPole (se completa en la pregunta 1, que redacta el Integrante 3).
7. Crea `configs/taxi_base.json` y valídalo.

## ✅ Criterios de aceptación
- [ ] Fórmula de codificación y decodificación implementada y verificada para los 500 estados.
- [ ] Tabla de significados con las coordenadas de R, G, Y, B.
- [ ] 3 ejemplos de estados con render y decodificación.
- [ ] Conteo de estados iniciales alcanzables y su explicación.
- [ ] `Q.shape == (500, 6)` explicado (cierra `R-4.1-d`).
- [ ] `configs/taxi_base.json` pasa `validar_config`.

## 🧪 Cómo verificar
```python
assert all(list(env.unwrapped.decode(s)) == list(decodificar(s)) for s in range(500))
```

## 🔗 Dependencias
Ninguna.

## 🤖 Notas para la IA acompañante
Explica la analogía con la conversión de bases numéricas. Asegúrate de que el estudiante entienda que el agente **no** "ve" el mapa: solo ve el entero.
