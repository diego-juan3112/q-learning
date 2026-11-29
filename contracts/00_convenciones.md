# 00 · Convenciones comunes

## Idioma y nombres

- Código, comentarios, celdas Markdown, commits e issues **en español**.
- Variables y funciones en `snake_case`. Constantes en `MAYUSCULAS`. Sin tildes en identificadores (`accion`, no `acción`). Las tildes sí van en los textos.
- Nombres canónicos (úsalos siempre igual): `estado`, `accion`, `recompensa`, `estado_siguiente`, `terminado`, `truncado`, `episodio`, `paso`, `alpha`, `gamma`, `epsilon`, `Q`.

## Entornos y versiones

| Constante | Valor |
|---|---|
| Gymnasium | `>= 1.3, < 2` (Taxi-v4 no existe en versiones anteriores) |
| Ids | `"CartPole-v1"`, `"Taxi-v4"` |
| Python | 3.11 – 3.13 |

Crear entornos **siempre** con `gym.make(ID, render_mode=...)`, que ya incluye el `TimeLimit` oficial (500 pasos en CartPole y 200 en Taxi). No cambies `max_episode_steps`, porque los criterios de éxito dependen de él.

## Semillas (reproducibilidad)

| Uso | Rango de semillas | Regla |
|---|---|---|
| Entrenamiento | `config["semilla"] + episodio` (episodio empieza en 1) | Base por defecto `42`. |
| Evaluación (R-4.7-a) | `range(10_000, 10_000 + N)` con `N >= 100` | Distintas a las de entrenamiento. **Las mismas** para el agente Q y el aleatorio. |
| Demostración (R-4.8-a) | `[2026, 2027, 2028]` (o las que elijas, **fijadas antes de ejecutar**) | No se descartan episodios fallidos. |
| Generador de exploración | `np.random.default_rng(config["semilla"])` | Un solo `rng` por entrenamiento: nada de `np.random.rand` global. |

## Éxito de un episodio

| Entorno | `exito = True` cuando… |
|---|---|
| CartPole-v1 | El episodio llega a **500 pasos** (`truncado=True` y `terminado=False`). |
| Taxi-v4 | El episodio **termina** (`terminado=True`) con la última recompensa `+20` (entrega correcta). |

## Terminado vs truncado (muy importante para la fórmula)

- `terminado=True`: el problema **acabó de verdad** (la barra cayó o el pasajero fue entregado). En la actualización **no hay futuro**: `objetivo = r`.
- `truncado=True`: se acabó el **tiempo** (límite de pasos), pero el estado no es terminal. En la actualización **sí** se usa el futuro: `objetivo = r + γ · max Q(s′, ·)`.
- El episodio se corta con `terminado or truncado`, pero solo `terminado` anula el futuro.

```python
futuro = 0.0 if terminado else float(np.max(Q[estado_siguiente]))
objetivo = recompensa + gamma * futuro
error_td = objetivo - Q[estado, accion]
Q[estado, accion] += alpha * error_td
```

## Acciones (nombres para mostrar)

| Entorno | Índice → nombre |
|---|---|
| CartPole | `0: "← Izquierda"`, `1: "→ Derecha"` |
| Taxi | `0: "↓ Sur"`, `1: "↑ Norte"`, `2: "→ Este"`, `3: "← Oeste"`, `4: "Recoger"`, `5: "Dejar"` |

## Representación de la tabla Q

- **Siempre** un `np.ndarray` de 2 dimensiones con forma `(n_estados, n_acciones)` y `dtype=float`.
- El estado que entra a Q es **un entero** `0 <= s < n_estados`:
  - Taxi: el observable ya es un entero.
  - CartPole: la tupla de *bins* `(i_x, i_v, i_θ, i_ω)` se convierte en entero con `np.ravel_multi_index(tupla, bins)`. Así las herramientas comunes funcionan igual en ambos entornos.

## Gráficas

- Toda gráfica lleva título, nombre de ejes con unidades (`episodio`, `pasos`, `recompensa acumulada`, `valor Q`) y leyenda si hay varias series.
- Justo después va una celda Markdown **"📌 Interpretación"** escrita con los números reales que muestra la gráfica.

## Notebooks

- Antes de cada PR: **Kernel → Restart & Run All** sin errores.
- No se borran salidas: los notebooks se entregan **ejecutados** (R-7-d).
- Las celdas de interpretación empiezan con `📌 Interpretación`. Las celdas donde se usó IA para redactar deben ser revisadas y ajustadas por el integrante antes del commit.
