---
id: P1-06
titulo: "[P1-06] Gráficas de desempeño e interpretación de CartPole (§7 · 4.5)"
milestone: "Integrante 1 · CartPole-v1"
asignados: [SilvaG35083]
labels: [integrante-1-cartpole, "tipo:analisis", "seccion:4.5", sincronizacion]
depende_de: [P3-06]
rids: [R-4.5-a, R-4.5-b, R-4.5-c, R-4.5-d]
---

## 🎯 Objetivo
Generar las tres gráficas obligatorias para CartPole con las herramientas comunes y escribir, debajo de cada una, una interpretación basada en lo que **realmente** muestran.

## 📚 Qué vas a aprender
- A leer curvas de aprendizaje: tendencia, fluctuaciones, mesetas y caídas ("olvido").
- Por qué en CartPole **recompensa acumulada = pasos** (+1 por paso) y por qué es deseable que los pasos **aumenten**.
- Media móvil: qué tamaño de ventana suaviza sin esconder información.

## 📄 Requisitos que cubre
`R-4.5-a` recompensa con media móvil · `R-4.5-b` evolución de Q de un estado · `R-4.5-c` pasos por episodio · `R-4.5-d` títulos, ejes, unidades e interpretación real.

## 📂 Archivos
- `notebooks/Qlearning_CartPole.ipynb` → §7.

## 🔌 Contratos
- [`contracts/20_api_herramientas.md`](../../contracts/20_api_herramientas.md) §2 (`graficar_recompensa`, `graficar_pasos`, `graficar_evolucion_q`, `graficar_exito`)
- [`contracts/00_convenciones.md`](../../contracts/00_convenciones.md) sección "Gráficas"

## 🪜 Pasos sugeridos
1. Actualiza tu rama con `main` para tener `herramientas-v1`.
2. `graficar_recompensa(res.historial, ventana=100)`, más un "📌 Interpretación": ¿cuándo empieza a subir la media? ¿cuánto fluctúa? ¿hay caídas? ¿por qué (ε todavía alto, α)?
3. `graficar_evolucion_q(res.instantaneas, estado, ["← Izquierda", "→ Derecha"])` para uno de tus estados de {{P1-05}}, más su interpretación (¿cuándo cambia la preferencia?).
4. `graficar_pasos(res.historial, ventana=100)`, más su interpretación: explica que aquí coincide con la recompensa y por qué es bueno que suba hasta 500.
5. Opcional: `graficar_exito` (proporción de episodios que llegan a 500).

## ✅ Criterios de aceptación
- [ ] Las 3 gráficas obligatorias, con título, ejes y unidades.
- [ ] Debajo de cada una, un "📌 Interpretación" con al menos 2 cifras leídas de la gráfica o del historial.
- [ ] Se explica explícitamente que en CartPole recompensa = pasos y por qué es deseable que aumenten.

## 🧪 Cómo verificar
Restart & Run All. Pide a otro integrante que lea solo la §7 y diga si entiende qué aprendió el agente.

## 🔗 Dependencias
**{{P3-06}} (publicación de `herramientas-v1`).** Mientras tanto puedes avanzar en {{P1-05}} o preparar las interpretaciones con gráficas propias de matplotlib en tu laboratorio.

## 🤖 Notas para la IA acompañante
No describas la gráfica de forma genérica ("la recompensa aumenta con el tiempo"): pide al estudiante los números (`historial.recompensa.rolling(100).mean()` en ciertos episodios) y úsalos. Si una herramienta de P3 falla, repórtalo en un comentario de {{P3-06}} y no la modifiques tú (es archivo de otro integrante).
