# 10 · API de entrenamiento (`entrenar_qlearning` y `ResultadoEntrenamiento`)

**Implementan:** Integrante 1 (en `Qlearning_CartPole.ipynb`) e Integrante 2 (en `Qlearning_Taxi.ipynb`). Integrante 3 también implementa una versión de referencia en su laboratorio para tener datos de prueba.
**Consumen:** las herramientas de `src/herramientas_rl.py` (Integrante 3).

Cada integrante escribe **su propia** función de entrenamiento: así los tres aprenden Q-learning y nadie depende del código de otro. Lo que se acuerda aquí es **la forma de la entrada y de la salida**.

## Firma

```python
def entrenar_qlearning(
    crear_env: Callable[[], gym.Env],        # fábrica: lambda: gym.make("Taxi-v4")
    config: dict,                            # cumple schemas/config_entrenamiento.schema.json
    codificar_estado: Callable[[Any], int],  # obs -> entero en [0, n_estados)
    n_estados: int,
) -> ResultadoEntrenamiento:
    ...
```

- Taxi: `codificar_estado = lambda obs: int(obs)` y `n_estados = 500`.
- CartPole: `codificar_estado = discretizar` (ver contrato 30) y `n_estados = prod(bins)`.
- `n_acciones` se toma de `env.action_space.n`.

## Clase de resultado (definida en `src/contratos.py`)

```python
@dataclass
class ResultadoEntrenamiento:
    Q: np.ndarray                         # (n_estados, n_acciones), Q final
    historial: pd.DataFrame               # una fila por episodio (schemas/fila_historial)
    trazas: list[dict]                    # actualizaciones registradas (schemas/registro_traza)
    instantaneas: dict[int, np.ndarray]   # episodio -> copia de Q al TERMINAR ese episodio
    config: dict                          # la config usada (copia)
```

## Algoritmo esperado (lo mínimo que debe hacer)

```text
rng = np.random.default_rng(config["semilla"])
Q = ceros(n_estados, n_acciones)
para episodio en 1..config["episodios"]:
    epsilon = max(epsilon_minimo, epsilon_inicial * decaimiento_epsilon ** (episodio - 1))
    obs, info = env.reset(seed=config["semilla"] + episodio)
    s = codificar_estado(obs)
    repetir hasta terminado o truncado:
        a = aleatoria  si rng.random() < epsilon     (explorar)
            argmax(Q[s]) en otro caso, rompiendo empates al azar con rng   (explotar)
        obs2, r, terminado, truncado, info = env.step(a)
        s2 = codificar_estado(obs2)
        futuro   = 0 si terminado, si no max(Q[s2])          # ¡truncado NO anula el futuro!
        objetivo = r + gamma * futuro
        error_td = objetivo - Q[s, a]
        Q[s, a] += alpha * error_td
        si episodio en config["episodios_traza"]: guardar registro de traza
        s = s2
    guardar fila de historial
    si episodio en config["episodios_instantanea"]: instantaneas[episodio] = Q.copy()
```

`max_pasos_episodio` en la config es **informativo**: el corte real lo hace el `TimeLimit` de `gym.make`. Si quieres un límite menor para entrenar más rápido, documéntalo y justifícalo.

## Registro de traza (una actualización de Q)

Cumple `schemas/registro_traza.schema.json`. Cada registro tiene exactamente los campos de la tabla de la sección 4.4 (R-4.4-a):

| Campo | Tipo | Significado |
|---|---|---|
| `episodio`, `paso` | int | Identificación de la transición (`paso` empieza en 1). |
| `estado`, `accion`, `estado_siguiente` | int | s, a, s′ (ya codificados). |
| `recompensa` | float | r |
| `terminado`, `truncado` | bool | Banderas de `env.step`. |
| `q_anterior` | float | Q(s,a) **antes** de actualizar. |
| `max_q_siguiente` | float \| null | max Q(s′,·) **antes** de actualizar. `null` si `terminado`. |
| `objetivo` | float | r + γ·max Q(s′,·), o r si terminado. |
| `error_td` | float | objetivo − q_anterior. |
| `q_nuevo` | float | q_anterior + α·error_td. |
| `alpha`, `gamma`, `epsilon` | float | Hiperparámetros vigentes en ese paso. |
| `exploro` | bool | `True` si la acción fue aleatoria (exploración). |
| `q_fila_anterior` | list[float] | Q(s,·) completa antes de actualizar (sirve para ver el cambio de la acción preferida). |
| `observacion` | list[float] \| int | *(opcional)* Observación cruda (útil en CartPole para mostrar la discretización). |

`validar_trazas()` comprueba también la **aritmética** (objetivo, error y Q nuevo coherentes con una tolerancia de 1e-9). Si falla, tu actualización está mal implementada.

**Tamaño:** no registres todos los pasos de todos los episodios (en CartPole serían millones). Registra solo los episodios de `config["episodios_traza"]` (por ejemplo, `[1, 2, 10, 100, 1000, último]`).

## Fila de historial (un episodio)

Cumple `schemas/fila_historial.schema.json`.

| Columna | Tipo | Notas |
|---|---|---|
| `episodio` | int | Desde 1. |
| `recompensa` | float | Suma de recompensas del episodio. |
| `pasos` | int | Número de `env.step` ejecutados. |
| `exito` | bool | Según `00_convenciones.md`. |
| `terminado`, `truncado` | bool | Banderas del **último** paso. |
| `epsilon` | float | Epsilon usado en el episodio. |
| `recogidas_ilegales` | int | *(solo Taxi)* veces que se ejecutó la acción 4 con recompensa −10. |
| `entregas_ilegales` | int | *(solo Taxi)* veces que se ejecutó la acción 5 con recompensa −10. |

## Instantáneas

`instantaneas[episodio] = Q.copy()` al **terminar** los episodios de `config["episodios_instantanea"]`. Incluye siempre el **primero** y el **último** episodio. Se usan para R-4.4-b/c/e y para la gráfica R-4.5-b.

## Guardar y cargar

`src/contratos.py` ya trae `guardar_resultado(resultado, carpeta, nombre)` y `cargar_resultado(carpeta, nombre)`, con el formato de [`50_resultados.md`](50_resultados.md). No inventes otro formato.
