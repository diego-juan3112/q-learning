---
id: P2-01
titulo: "[P2-01] Explorar y caracterizar Taxi-v4 (§2 · 4.1)"
milestone: "Integrante 2 · Taxi-v4"
asignados: [diego-juan3112]
labels: [integrante-2-taxi, "tipo:analisis", "seccion:4.1"]
depende_de: []
rids: [R-4.1-a, R-4.1-b, R-4.1-c, R-4.1-e]
---

## 🎯 Objetivo
Completar la **§2 "Exploración y comprensión del entorno"** del notebook de Taxi: el mapa, qué observa el agente, sus 6 acciones, el sistema de recompensas (−1, +20, −10) y cuándo termina o se trunca un episodio, todo comprobado con código.

## 📚 Qué vas a aprender
- Un entorno con **acciones de distinta naturaleza** (moverse vs recoger o dejar) y **penalizaciones** por acciones ilegales.
- La diferencia entre **terminación** (entrega correcta) y **truncamiento** (200 pasos).
- `info["action_mask"]`: qué acciones cambian el estado (chocar con una pared es un no-op que cuesta −1).

## 📄 Requisitos que cubre
`R-4.1-a` objetivo, estados y acciones · `R-4.1-b` recompensas · `R-4.1-c` terminación y truncamiento · `R-4.1-e` render y acciones explicadas. (`R-4.1-d` se completa en {{P2-02}}).

## 📂 Archivos
- `notebooks/Qlearning_Taxi.ipynb` → §2.

## 🔌 Contratos
- [`contracts/31_notebook_taxi.md`](../../contracts/31_notebook_taxi.md) (fila §2)
- [`contracts/00_convenciones.md`](../../contracts/00_convenciones.md) (nombres de acciones, éxito, terminado vs truncado)
- Documentación: https://gymnasium.farama.org/environments/toy_text/taxi/

## 🪜 Pasos sugeridos
1. `env = gym.make("Taxi-v4", render_mode="ansi")`, más `observation_space`, `action_space` y `spec.max_episode_steps`.
2. Describe el mapa 5×5, las 4 ubicaciones R, G, Y, B y las paredes (imprime `env.render()` en modo `ansi`). Muestra también una imagen en `rgb_array`.
3. Tabla de acciones: índice → nombre del contrato (`↓ Sur`, `↑ Norte`, `→ Este`, `← Oeste`, `Recoger`, `Dejar`).
4. Tabla de recompensas, **verificada** con pasos reales:
   - un movimiento (−1);
   - un choque con una pared (−1, el estado no cambia: muéstralo con `action_mask`);
   - una recogida ilegal (−10);
   - una entrega ilegal (−10).
5. Muestra una secuencia manual que **recoja y entregue** al pasajero (puedes planearla mirando el mapa) y llegue a `terminated=True` con +20.
6. Explica el truncamiento en 200 pasos.
7. "📌 Interpretación": ¿por qué Taxi es más "fácil" de representar que CartPole, pero tiene más acciones peligrosas?

## ✅ Criterios de aceptación
- [ ] Mapa explicado (render `ansi` y `rgb_array`).
- [ ] Tabla de las 6 acciones con sus nombres.
- [ ] Tabla de recompensas comprobada con `step` reales (−1, −10, +20).
- [ ] Ejemplo de no-op contra una pared y de `action_mask`.
- [ ] Un episodio manual que termina con éxito (`terminated=True`, r = +20).
- [ ] Truncamiento (200) explicado.

## 🧪 Cómo verificar
Restart & Run All de la §2; las salidas deben mostrar `Discrete(500)`, `Discrete(6)` y `200`.

## 🔗 Dependencias
Ninguna.

## 🤖 Notas para la IA acompañante
Usa `env.unwrapped.decode(estado)` para explicar dónde están el taxi y el pasajero en cada paso de la secuencia manual. Las explicaciones deben corresponder a **las salidas obtenidas**.
