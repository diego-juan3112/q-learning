---
id: P1-01
titulo: "[P1-01] Explorar y caracterizar CartPole-v1 (§2 · 4.1)"
milestone: "Integrante 1 · CartPole-v1"
asignados: [SilvaG35083]
labels: [integrante-1-cartpole, "tipo:analisis", "seccion:4.1"]
depende_de: []
rids: [R-4.1-a, R-4.1-b, R-4.1-c, R-4.1-e]
---

## 🎯 Objetivo
Completar la **§2 "Exploración y comprensión del entorno"** del notebook de CartPole: que cualquiera que la lea entienda qué observa el agente, qué puede hacer, cómo se le premia y cuándo acaba un episodio, comprobado con código y no solo citado de la documentación.

## 📚 Qué vas a aprender
- Los componentes de un problema de RL en Gymnasium: `observation_space`, `action_space`, `reset()`, `step()`.
- La diferencia entre **terminación** (el problema acabó: la barra cayó) y **truncamiento** (se acabó el tiempo: 500 pasos). Esta diferencia cambia la fórmula de Q-learning más adelante.
- Por qué un espacio de observación **continuo** (`Box`) no cabe directamente en una tabla.

## 📄 Requisitos que cubre
`R-4.1-a` objetivo, estados y acciones · `R-4.1-b` recompensas · `R-4.1-c` terminación y truncamiento · `R-4.1-e` render y acciones explicadas. (`R-4.1-d`, el tamaño de Q, se completa en {{P1-02}}).

## 📂 Archivos
- `notebooks/Qlearning_CartPole.ipynb` → solo la §2.
- Opcional: `notebooks/laboratorio/P1_*.ipynb` para borradores.

## 🔌 Contratos
- [`contracts/30_notebook_cartpole.md`](../../contracts/30_notebook_cartpole.md) (fila §2)
- [`contracts/00_convenciones.md`](../../contracts/00_convenciones.md) (terminado vs truncado, nombres de acciones)
- Documentación: https://gymnasium.farama.org/environments/classic_control/cart_pole/
- Referencia de clase: notebook "Q-learning en el FrozenLake original con render y animación", §1–§3 (plataforma del curso; guárdalo localmente en `docs/fuente/`, que git ignora).

## 🪜 Pasos sugeridos
1. Crea el entorno: `env = gym.make("CartPole-v1", render_mode="rgb_array")` y muestra `env.observation_space`, `env.action_space` y `env.spec.max_episode_steps`.
2. Construye una **tabla Markdown** con las 4 variables: índice, nombre, unidad, rango de terminación y rango en `observation_space`. Señala que las velocidades no tienen límite útil.
3. Explica la recompensa (+1 por cada paso, incluido el último) y compruébala imprimiendo `r` en algunos `step`.
4. Muestra el **render** del estado inicial (`plt.imshow(env.render())`).
5. Ejecuta 3–5 acciones manuales (por ejemplo, siempre derecha) e imprime una tabla paso / acción / observación / r / terminado / truncado. Explica por qué empujar siempre al mismo lado hace caer la barra rápido.
6. Demuestra la **terminación** (por ángulo o por posición) y explica el **truncamiento** en 500 pasos (`env.spec.max_episode_steps`).
7. Cierra con un "📌 Interpretación": ¿por qué este entorno es más difícil para Q-learning tabular que FrozenLake?

## ✅ Criterios de aceptación
- [ ] Tabla de las 4 variables con su significado físico y sus límites.
- [ ] Acciones 0/1 explicadas con sus nombres del contrato (`← Izquierda`, `→ Derecha`).
- [ ] Recompensa verificada con `step` reales.
- [ ] Terminación (|θ| > 12° ≈ 0,2095 rad, |x| > 2,4) y truncamiento (500) explicados; se muestra al menos un episodio que termina con `terminated=True`.
- [ ] Render visible y 3+ acciones manuales con su consecuencia explicada.
- [ ] La §2 corre sin errores con Restart & Run All.

## 🧪 Cómo verificar
Kernel → Restart & Run All. Revisa que las salidas muestran `Box(4,)`, `Discrete(2)` y `max_episode_steps = 500`.

## 🔗 Dependencias
Ninguna (solo {{P1-00}}, que es tuya).

## 🤖 Notas para la IA acompañante
Puedes generar el código de exploración, pero las explicaciones deben referirse a **las salidas que realmente aparecieron**. Insiste en la diferencia entre `terminated` y `truncated`: el estudiante la necesitará en {{P1-03}} y en el video.
