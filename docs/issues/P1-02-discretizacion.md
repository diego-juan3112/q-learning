---
id: P1-02
titulo: "[P1-02] Diseñar e implementar la discretización de CartPole (§3 · 4.2)"
milestone: "Integrante 1 · CartPole-v1"
asignados: [SilvaG35083]
labels: [integrante-1-cartpole, "tipo:implementacion", "seccion:4.2"]
depende_de: []
rids: [R-4.2-cp-a, R-4.2-cp-b, R-4.2-cp-c, R-4.2-cp-d, R-4.1-d]
---

## 🎯 Objetivo
Convertir la observación continua de CartPole `(x, ẋ, θ, θ̇)` en **un entero** que sirva de índice de fila en la tabla Q, y **justificar** cada decisión (límites, número de divisiones y tamaño resultante de Q).

## 📚 Qué vas a aprender
- **Por qué** Q-learning tabular necesita estados discretos: una tabla no puede tener una fila por cada número real.
- El *trade-off* de la discretización: más bins dan más precisión, pero también una Q más grande, más estados que casi nunca se visitan y un aprendizaje más lento ("maldición de la dimensionalidad").
- `np.digitize`, `np.clip`, `np.ravel_multi_index` y cómo estimar rangos con **percentiles** de datos simulados.

## 📄 Requisitos que cubre
`R-4.2-cp-a` discretizar las 4 variables · `R-4.2-cp-b` justificar intervalos, límites y divisiones · `R-4.2-cp-c` efecto en el tamaño de Q · `R-4.2-cp-d` ejemplo de observación → estado · `R-4.1-d` dimensiones de Q.

## 📂 Archivos
- `notebooks/Qlearning_CartPole.ipynb` → §3.
- `configs/cartpole_base.json` (créalo a partir de `configs/plantilla_cartpole.config.json`, con tu `discretizacion`).

## 🔌 Contratos
- [`contracts/30_notebook_cartpole.md`](../../contracts/30_notebook_cartpole.md) (fila §3 y sección "Decisiones de diseño")
- [`contracts/00_convenciones.md`](../../contracts/00_convenciones.md) (Q es 2D: la tupla pasa a entero con `ravel_multi_index`)
- [`contracts/schemas/config_entrenamiento.schema.json`](../../contracts/schemas/config_entrenamiento.schema.json) (campo `discretizacion`)

## 🪜 Pasos sugeridos
1. **Datos:** ejecuta ~200–500 episodios con acciones aleatorias, guarda todas las observaciones y dibuja un **histograma por variable**. Calcula los percentiles 1 % y 99 %.
2. **Límites:**
   - Para `x` y `θ` usa los umbrales de terminación (±2,4 y ±0,2095 rad).
   - Para `ẋ` y `θ̇` usa los percentiles del paso 1. Recuerda que un agente que ya aprendió se mueve distinto al aleatorio: comenta ese riesgo.
3. **Divisiones:** elige `BINS` por variable y explica por qué (normalmente el ángulo y la velocidad angular necesitan más resolución, porque deciden si la barra cae).
4. Implementa:
   ```python
   BINS = (...)
   LIMITES = [...]
   BORDES = [np.linspace(lo, hi, n + 1)[1:-1] for (lo, hi), n in zip(LIMITES, BINS)]
   def discretizar_tupla(obs) -> tuple[int, ...]: ...
   def discretizar(obs) -> int: return int(np.ravel_multi_index(discretizar_tupla(obs), BINS))
   N_ESTADOS = int(np.prod(BINS))
   ```
5. **Tamaño de Q:** tabla comparativa con 2–3 alternativas de bins (por ejemplo `(1,1,6,12)`, `(3,3,6,6)`, `(6,6,12,12)`) que muestre el número de estados y las celdas de Q. Comenta el efecto esperado en la velocidad de aprendizaje.
6. **Ejemplo paso a paso (R-4.2-cp-d):** toma 2 observaciones reales y muestra, para cada variable, valor → bin, luego la tupla y luego el entero.
7. Pruebas rápidas en una celda: valores extremos (±inf o muy grandes) caen en el primer o el último bin; `0 <= discretizar(obs) < N_ESTADOS` para 10 000 observaciones.
8. Guarda `BINS` y `LIMITES` en `configs/cartpole_base.json` y valida con `validar_config`.

## ✅ Criterios de aceptación
- [ ] Histogramas de las 4 variables con títulos y ejes, y una tabla de percentiles.
- [ ] Tabla "variable · límites · bins · justificación".
- [ ] `discretizar(obs) -> int` usa las 4 variables y recorta los valores fuera de rango.
- [ ] Tabla comparativa de tamaños de Q (2–3 alternativas) con su comentario.
- [ ] Ejemplo paso a paso con 2 observaciones reales.
- [ ] Se imprime `Q.shape == (N_ESTADOS, 2)` y se explica (cierra `R-4.1-d`).
- [ ] `configs/cartpole_base.json` pasa `validar_config`.

## 🧪 Cómo verificar
```python
assert all(0 <= discretizar(o) < N_ESTADOS for o in observaciones)
validar_config(json.load(open("../configs/cartpole_base.json", encoding="utf-8")))
```
En el PR, el check `contratos` del CI vuelve a validar todos los JSON de `configs/`.

## 🔗 Dependencias
Ninguna.

## 🤖 Notas para la IA acompañante
Explica el *trade-off* antes de proponer números. Los bins que elijas aquí son una **primera versión**: en {{P1-04}} el estudiante puede ajustarlos si el agente no aprende, y ese cambio debe quedar documentado. No pongas límites "mágicos" sin mostrar el dato (percentil) que los respalda.
