# 20 · API de herramientas comunes (`src/herramientas_rl.py`)

**Implementa:** Integrante 3 (`aisc7`).
**Consumen:** Integrante 1 (CartPole) e Integrante 2 (Taxi), a partir de la versión publicada `herramientas-v1`.

Estas funciones **no saben** de qué entorno se trata: reciben la tabla Q, el historial, las trazas y las funciones `crear_env`, `codificar_estado` y `es_exito`. Por eso sirven para ambos notebooks. El archivo ya existe con las firmas y docstrings y cada función lanza `NotImplementedError` hasta que se implementa.

> Mientras `herramientas-v1` no esté publicada, P1 y P2 **no están bloqueados**: sus issues 00–05 no usan estas funciones. Si necesitas una gráfica rápida antes, hazla con matplotlib directo en tu laboratorio.

## Cómo se importan

```python
# Durante el desarrollo (celda 1 del notebook)
import sys; sys.path.insert(0, "../src")
from contratos import *
from herramientas_rl import *
```

En el cierre (issues P1-09 y P2-09) esa celda se reemplaza por dos celdas con `%load ../src/contratos.py` y `%load ../src/herramientas_rl.py`, para que el notebook entregado sea **autocontenido**.

## 1. Trazas y sustitución numérica (R-4.4-a, R-5-b)

```python
def explicar_actualizacion(registro: dict, decimales: int = 4) -> str
```
Devuelve un texto en Markdown con la sustitución numérica completa, con coma decimal. Ejemplo para una transición no terminal:
```
Q nuevo = Q(s,a) + α [r + γ·max Q(s′,a′) − Q(s,a)]
        = 2 + 0,1 [1 + 0,95 × 4 − 2]
        = 2 + 0,1 × 2,8
        = 2,28   (cambio: +0,28)
```
Si `terminado=True`, debe decir explícitamente que **no hay futuro** y usar `objetivo = r`.

```python
def tabla_actualizaciones(trazas: list[dict], indices: list[int]) -> pd.DataFrame
```
Una **columna** por actualización elegida y una **fila** por elemento de la tabla de la sección 4.4 (en ese orden: *Episodio y paso, Estado actual y acción, Estado siguiente, Recompensa, Valor Q anterior, Máximo Q futuro, Objetivo temporal, Error temporal, Valor Q actualizado*).

```python
def seleccionar_actualizaciones(trazas: list[dict], n: int = 3) -> list[int]
```
Sugiere índices de trazas **ilustrativas y distintas entre sí**: al menos una terminal, una con penalización (r < −1) si existe, y una donde `max_q_siguiente > 0` (propagación). Devuelve índices de la lista `trazas`.

## 2. Gráficas (R-4.5)

Todas devuelven `matplotlib.figure.Figure`, ponen título y ejes con unidades, y aceptan `titulo: str | None` y `ax=None`.

```python
def graficar_recompensa(historial: pd.DataFrame, ventana: int = 100, titulo=None, ax=None) -> Figure
def graficar_pasos(historial: pd.DataFrame, ventana: int = 100, solo_exitosos: bool = False, titulo=None, ax=None) -> Figure
def graficar_evolucion_q(instantaneas: dict[int, np.ndarray], estado: int, nombres_acciones: list[str], titulo=None, ax=None) -> Figure
def graficar_exito(historial: pd.DataFrame, ventana: int = 100, titulo=None, ax=None) -> Figure
```
- `graficar_recompensa` muestra la serie cruda (transparente) y la media móvil (línea gruesa).
- `graficar_evolucion_q` usa el eje x = episodio de la instantánea y una línea por acción. Marca dónde cambia la acción preferida (argmax).

```python
def evolucion_estado(instantaneas: dict[int, np.ndarray], estado: int, nombres_acciones: list[str]) -> pd.DataFrame
```
Tabla con una fila por instantánea, columnas = acciones y una columna `accion_preferida`. Sirve para R-4.4-c.

## 3. Evaluación (R-4.7)

```python
def politica_greedy(Q: np.ndarray) -> Callable[[int], int]                         # argmax, sin exploración
def politica_aleatoria(n_acciones: int, semilla: int) -> Callable[[int], int]

def evaluar_politica(
    crear_env: Callable[[], gym.Env],
    politica: Callable[[int], int],
    semillas: Sequence[int],                 # mismas para ambos agentes, >= 100
    codificar_estado: Callable[[Any], int],
    es_exito: Callable[[dict], bool],        # recibe el resumen del episodio (ver abajo)
    nombre_agente: str,
    Q_vigilada: np.ndarray | None = None,    # si se pasa, se verifica que no cambie
) -> tuple[dict, pd.DataFrame]
```
- Devuelve `(metricas, detalle_por_episodio)`. `metricas` cumple `schemas/metricas_evaluacion.schema.json`.
- Resumen del episodio que recibe `es_exito`: `{"recompensa", "pasos", "terminado", "truncado", "ultima_recompensa", "recogidas_ilegales", "entregas_ilegales"}`. Las métricas de Taxi se cuentan siempre: en CartPole quedan en 0 y se ignoran.
- Si `Q_vigilada` no es `None`, calcula un hash antes y después y pone `q_sin_cambios: true/false` (R-4.7-b).

```python
def comparar_agentes(metricas: list[dict]) -> pd.DataFrame   # tabla lado a lado lista para mostrar
```

Funciones `es_exito` sugeridas (cada notebook define la suya):
```python
es_exito_cartpole = lambda ep: ep["pasos"] >= 500 and not ep["terminado"]
es_exito_taxi     = lambda ep: ep["terminado"] and ep["ultima_recompensa"] == 20
```

## 4. Experimentos de hiperparámetros (R-4.6)

```python
def ejecutar_experimentos(
    fn_entrenar: Callable[[dict], ResultadoEntrenamiento],   # recibe una config completa
    config_base: dict,
    variantes: list[dict],          # [{"nombre": "alpha_0.05", "cambios": {"alpha": 0.05}, "hipotesis": "..."}]
) -> dict[str, ResultadoEntrenamiento]                        # incluye la clave "base"

def comparar_experimentos(resultados: dict[str, ResultadoEntrenamiento], ventana: int = 100, metrica: str = "recompensa") -> Figure
def resumen_experimentos(resultados: dict[str, ResultadoEntrenamiento], umbral: float, ventana: int = 100, ultimos: int = 100) -> pd.DataFrame
```
`resumen_experimentos` tiene una fila por configuración y estas columnas:
- `cambio`
- `episodio_umbral`: primer episodio en que la media móvil alcanza `umbral` (velocidad), o `NaN`.
- `media_final`: media de los últimos `ultimos` episodios.
- `std_final`: estabilidad.
- `tasa_exito_final`

## 5. Demostración (R-4.8)

```python
def demostrar_episodios(
    crear_env_render: Callable[[], gym.Env],   # con render_mode="rgb_array"
    Q: np.ndarray,
    codificar_estado: Callable[[Any], int],
    semillas: Sequence[int],                   # >= 3, fijadas antes de ejecutar
    nombres_acciones: list[str],
    max_fotogramas: int = 600,
    es_exito: Callable[[dict], bool] | None = None,   # misma función que en evaluar_politica
) -> list[dict]
```
Devuelve una lista con una entrada por episodio: `{"semilla", "exito", "recompensa", "pasos", "gif_bytes", "seguimiento": DataFrame}`.
- `seguimiento` tiene una fila por paso con las columnas `paso`, `estado`, `Q_<accion>` (una por acción), `accion_elegida`, `recompensa`, `terminado`, `truncado`. Esto cubre R-4.8-b.
- **No** descarta episodios fallidos.

```python
def mostrar_gif(gif_bytes: bytes)          # IPython.display.Image(data=..., format="gif")
```

## 6. Utilidades

```python
def media_movil(serie: pd.Series | np.ndarray, ventana: int) -> np.ndarray   # min_periods=1
```

## Versionado

- `herramientas-v1` = todas las funciones de arriba implementadas, con pruebas en `tests/test_herramientas.py` en verde. Se publica con un tag de git `herramientas-v1` (lo crea **una persona**, no la IA) y un comentario en las issues de P1 y P2 que dependen de ella.
- Cambios compatibles posteriores → `herramientas-v1.1`, etc. **No cambies firmas existentes**: solo agrega parámetros opcionales al final.
