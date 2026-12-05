"""Herramientas comunes de análisis, evaluación y demostración para Q-learning tabular.

Dueño: Integrante 3 (aisc7). Contrato: contracts/20_api_herramientas.md.

Estas funciones NO dependen del entorno: trabajan con la tabla Q (2D), el historial,
las trazas y funciones ``crear_env`` / ``codificar_estado`` / ``es_exito`` que cada
notebook define. Cada función lanza ``NotImplementedError`` hasta que se implementa en
las issues P3-01 … P3-05. Al publicar ``herramientas-v1`` (P3-06) ninguna debe lanzarlo.

Reglas:
- No cambies firmas: solo agrega parámetros opcionales al FINAL.
- Formato numérico para textos en español: coma decimal (2,28).
- Las gráficas devuelven ``matplotlib.figure.Figure`` y llevan título, ejes y unidades.
"""

from __future__ import annotations

from typing import Any, Callable, Sequence

import numpy as np
import pandas as pd

try:  # tipos opcionales: el módulo debe importarse aunque falte gymnasium
    from matplotlib.figure import Figure
except ImportError:  # pragma: no cover
    Figure = Any  # type: ignore[misc,assignment]

__all__ = [
    # 1. trazas
    "explicar_actualizacion", "tabla_actualizaciones", "seleccionar_actualizaciones",
    # 2. gráficas
    "media_movil", "graficar_recompensa", "graficar_pasos", "graficar_exito",
    "graficar_evolucion_q", "evolucion_estado",
    # 3. evaluación
    "politica_greedy", "politica_aleatoria", "evaluar_politica", "comparar_agentes",
    # 4. experimentos
    "ejecutar_experimentos", "comparar_experimentos", "resumen_experimentos",
    # 5. demostración
    "demostrar_episodios", "mostrar_gif",
]

FILAS_TABLA_44 = [
    "Episodio y paso",
    "Estado actual y acción",
    "Estado siguiente",
    "Recompensa",
    "Valor Q anterior",
    "Máximo Q futuro",
    "Objetivo temporal",
    "Error temporal",
    "Valor Q actualizado",
]


# =============================================================== 1. Trazas (P3-01)
def explicar_actualizacion(registro: dict, decimales: int = 4) -> str:
    """Sustitución numérica completa de una actualización (R-4.4-a, R-5-b).

    Ejemplo (no terminal), con coma decimal::

        Q nuevo = Q(s,a) + α [r + γ·max Q(s′,a′) − Q(s,a)]
                = 2 + 0,1 [1 + 0,95 × 4 − 2]
                = 2 + 0,1 × 2,8
                = 2,28   (cambio: +0,28)

    Si ``registro["terminado"]`` es True, debe indicar que no hay término futuro y que
    el objetivo es solo r.
    """
    if not isinstance(decimales, int) or decimales < 0:
        raise ValueError("decimales debe ser un entero no negativo.")

    def formatear(valor):
        texto = f"{valor:.{decimales}f}"
        if decimales:
            texto = texto.rstrip("0").rstrip(".")
        texto = texto.replace(".", ",")
        return f"({texto})" if valor < 0 else texto

    q = formatear(registro["q_anterior"])
    alpha = formatear(registro["alpha"])
    recompensa = formatear(registro["recompensa"])
    if registro["terminado"]:
        formula = "Q nuevo = Q(s,a) + α [r − Q(s,a)]"
        nota = "Sin término futuro (episodio terminado): objetivo = r."
        sustitucion = f"        = {q} + {alpha} [{recompensa} − {q}]"
    else:
        formula = "Q nuevo = Q(s,a) + α [r + γ·max Q(s′,a′) − Q(s,a)]"
        nota = "El truncamiento conserva el término futuro." if registro["truncado"] else ""
        gamma = formatear(registro["gamma"])
        futuro = formatear(registro["max_q_siguiente"])
        sustitucion = f"        = {q} + {alpha} [{recompensa} + {gamma} × {futuro} − {q}]"
    cambio = registro["q_nuevo"] - registro["q_anterior"]
    cambio_texto = f"{cambio:+.{decimales}f}".replace(".", ",")
    lineas = [formula, sustitucion,
              f"        = {q} + {alpha} × {formatear(registro['error_td'])}",
              f"        = {formatear(registro['q_nuevo'])}   (cambio: {cambio_texto})"]
    texto = "```text\n" + "\n".join(lineas) + "\n```"
    return nota + "\n\n" + texto if nota else texto


def tabla_actualizaciones(trazas: list[dict], indices: list[int]) -> pd.DataFrame:
    """Tabla de la sección 4.4: filas = FILAS_TABLA_44, una columna por índice elegido."""
    columnas, nombres = [], []
    for indice in indices:
        if indice < 0 or indice >= len(trazas):
            raise IndexError("El índice de traza está fuera de rango.")
        registro = trazas[indice]
        futuro = "Sin futuro (terminado)" if registro["terminado"] else str(registro["max_q_siguiente"]).replace(".", ",")
        valores = [
            f"{registro['episodio']}, {registro['paso']}",
            f"{registro['estado']}, {registro['accion']}",
            registro["estado_siguiente"], registro["recompensa"],
            registro["q_anterior"], futuro, registro["objetivo"],
            registro["error_td"], registro["q_nuevo"],
        ]
        columnas.append([str(valor).replace(".", ",") for valor in valores])
        nombres.append(f"Ep. {registro['episodio']} · paso {registro['paso']}")
    # La lista conserva una columna por índice, incluso si se repite un título.
    return pd.DataFrame(columnas, index=nombres, columns=FILAS_TABLA_44).T


def seleccionar_actualizaciones(trazas: list[dict], n: int = 3) -> list[int]:
    """Sugiere ``n`` índices ilustrativos y distintos: terminal, penalización (r < -1) si
    existe, y propagación (max_q_siguiente > 0). Completa con otros si faltan."""
    if not isinstance(n, int) or n < 0:
        raise ValueError("n debe ser un entero no negativo.")
    seleccionados = []
    prioridades = [
        [i for i, registro in enumerate(trazas) if registro["terminado"]],
        [i for i, registro in enumerate(trazas) if registro["recompensa"] < -1],
        [i for i, registro in enumerate(trazas)
         if not registro["terminado"] and registro["max_q_siguiente"] > 0],
    ]
    for candidatos in prioridades:
        for indice in candidatos:
            if len(seleccionados) < n and indice not in seleccionados:
                seleccionados.append(indice)
                break
    for indice in range(len(trazas)):
        if len(seleccionados) >= n:
            break
        if indice not in seleccionados:
            seleccionados.append(indice)
    return seleccionados


# ============================================================= 2. Gráficas (P3-02)
def media_movil(serie: pd.Series | np.ndarray, ventana: int) -> np.ndarray:
    """Media móvil con min_periods=1 (misma longitud que la serie)."""
    if not isinstance(ventana, int) or ventana < 1:
        raise ValueError("ventana debe ser un entero positivo.")
    return pd.Series(serie).rolling(ventana, min_periods=1).mean().to_numpy()


def graficar_recompensa(historial: pd.DataFrame, ventana: int = 100, titulo: str | None = None, ax=None) -> Figure:
    """Recompensa acumulada por episodio (cruda, transparente) + media móvil (R-4.5-a)."""
    import matplotlib.pyplot as plt

    tendencia = media_movil(historial["recompensa"], ventana)
    if ax is None:
        _, ax = plt.subplots()
    ax.plot(historial["episodio"], historial["recompensa"], alpha=0.25, color="C0", label="Por episodio")
    ax.plot(historial["episodio"], tendencia, linewidth=2, color="C0", label=f"Media móvil ({ventana})")
    ax.set(title=titulo or "Recompensa durante el entrenamiento", xlabel="Episodio",
           ylabel="Recompensa acumulada")
    ax.legend()
    return ax.figure


def graficar_pasos(historial: pd.DataFrame, ventana: int = 100, solo_exitosos: bool = False,
                   titulo: str | None = None, ax=None) -> Figure:
    """Pasos por episodio con media móvil; ``solo_exitosos`` filtra exito==True (R-4.5-c)."""
    import matplotlib.pyplot as plt

    datos = historial.loc[historial["exito"]] if solo_exitosos else historial
    # Al filtrar, la ventana cuenta episodios exitosos y conserva su número original.
    tendencia = media_movil(datos["pasos"], ventana)
    if ax is None:
        _, ax = plt.subplots()
    ax.plot(datos["episodio"], datos["pasos"], alpha=0.25, color="C0", label="Por episodio")
    etiqueta = "Media móvil de éxitos" if solo_exitosos else "Media móvil"
    ax.plot(datos["episodio"], tendencia, linewidth=2, color="C0", label=f"{etiqueta} ({ventana})")
    titulo_base = "Pasos en episodios exitosos" if solo_exitosos else "Pasos durante el entrenamiento"
    ax.set(title=titulo or titulo_base, xlabel="Episodio", ylabel="Duración (pasos)")
    ax.legend()
    return ax.figure


def graficar_exito(historial: pd.DataFrame, ventana: int = 100, titulo: str | None = None, ax=None) -> Figure:
    """Tasa de éxito móvil (proporción 0–1) por episodio."""
    import matplotlib.pyplot as plt

    tendencia = media_movil(historial["exito"], ventana)
    if ax is None:
        _, ax = plt.subplots()
    ax.plot(historial["episodio"], tendencia, color="C0", label=f"Media móvil ({ventana})")
    ax.set(title=titulo or "Tasa de éxito durante el entrenamiento", xlabel="Episodio",
           ylabel="Tasa de éxito (proporción)", ylim=(0, 1))
    ax.legend()
    return ax.figure


def evolucion_estado(instantaneas: dict[int, np.ndarray], estado: int, nombres_acciones: list[str]) -> pd.DataFrame:
    """Una fila por instantánea (índice = episodio), columnas = acciones + 'accion_preferida'."""
    if estado < 0:
        raise IndexError("estado debe ser un índice no negativo.")
    filas, episodios = [], []
    for episodio, Q in sorted(instantaneas.items()):
        if Q.ndim != 2 or Q.shape[1] != len(nombres_acciones):
            raise ValueError("Los nombres de acciones deben coincidir con las columnas de Q.")
        fila = Q[estado].tolist()
        # argmax elige el primer máximo en caso de empate, igual que la política greedy.
        fila.append(nombres_acciones[int(np.argmax(Q[estado]))])
        filas.append(fila)
        episodios.append(episodio)
    tabla = pd.DataFrame(filas, index=episodios, columns=[*nombres_acciones, "accion_preferida"])
    tabla.index.name = "episodio"
    return tabla


def graficar_evolucion_q(instantaneas: dict[int, np.ndarray], estado: int, nombres_acciones: list[str],
                         titulo: str | None = None, ax=None) -> Figure:
    """Q(estado, a) a lo largo de las instantáneas, una línea por acción; marca los cambios
    de acción preferida (R-4.5-b, R-4.4-c)."""
    import matplotlib.pyplot as plt

    tabla = evolucion_estado(instantaneas, estado, nombres_acciones)
    if ax is None:
        _, ax = plt.subplots()
    for indice, nombre in enumerate(nombres_acciones):
        ax.plot(tabla.index, tabla[nombre], color=f"C{indice % 10}", label=nombre)
    preferidas = tabla["accion_preferida"].tolist()
    primer_cambio = True
    for indice in range(1, len(tabla)):
        if preferidas[indice] != preferidas[indice - 1]:
            ax.axvline(tabla.index[indice], color="gray", linestyle="--", alpha=0.6,
                       label="Cambio de acción preferida" if primer_cambio else None)
            primer_cambio = False
    ax.set(title=titulo or f"Evolución de Q en el estado {estado}", xlabel="Episodio",
           ylabel="Valor Q (recompensa descontada)")
    ax.legend()
    return ax.figure


# ============================================================ 3. Evaluación (P3-03)
def politica_greedy(Q: np.ndarray) -> Callable[[int], int]:
    """Consulta argmax Q[s] sin explorar; los empates favorecen el primer índice."""
    if Q.ndim != 2 or 0 in Q.shape:
        raise ValueError("Q debe ser una tabla 2D no vacía.")

    def elegir(estado):
        if estado < 0 or estado >= Q.shape[0]:
            raise IndexError("El estado está fuera de la tabla Q.")
        return int(np.argmax(Q[estado]))

    return elegir


def politica_aleatoria(n_acciones: int, semilla: int) -> Callable[[int], int]:
    """Política uniforme aleatoria con su propio np.random.default_rng(semilla)."""
    if not isinstance(n_acciones, (int, np.integer)) or n_acciones < 1:
        raise ValueError("n_acciones debe ser un entero positivo.")
    rng = np.random.default_rng(semilla)
    return lambda estado: int(rng.integers(n_acciones))


def evaluar_politica(
    crear_env: Callable[[], Any],
    politica: Callable[[int], int],
    semillas: Sequence[int],
    codificar_estado: Callable[[Any], int],
    es_exito: Callable[[dict], bool],
    nombre_agente: str,
    Q_vigilada: np.ndarray | None = None,
) -> tuple[dict, pd.DataFrame]:
    """Ejecuta un episodio por semilla y devuelve (metricas, detalle_por_episodio).

    - ``metricas`` cumple contracts/schemas/metricas_evaluacion.schema.json.
    - ``es_exito`` recibe {"recompensa", "pasos", "terminado", "truncado",
      "ultima_recompensa", "recogidas_ilegales", "entregas_ilegales"}.
    - Recogidas/entregas ilegales: acción 4/5 con recompensa -10 (Taxi); en CartPole quedan 0.
    - Si ``Q_vigilada`` no es None: hash antes/después → ``q_sin_cambios`` (R-4.7-b).
    - El llamador comparte las semillas entre agentes y las separa del entrenamiento.
    - La desviación estándar es poblacional (ddof=0); sin éxitos, su media de pasos es None.
    """
    import hashlib

    semillas = list(semillas)
    if len(semillas) < 100:
        raise ValueError("La evaluación requiere al menos 100 episodios.")
    if any(not isinstance(semilla, (int, np.integer)) for semilla in semillas):
        raise ValueError("Las semillas deben ser enteras.")
    hash_antes = None if Q_vigilada is None else hashlib.sha256(Q_vigilada.tobytes()).digest()
    filas = []
    env = crear_env()
    try:
        entorno = env.spec.id
        for semilla in semillas:
            observacion, _ = env.reset(seed=int(semilla))
            estado = int(codificar_estado(observacion))
            terminado = truncado = False
            recompensa_total = 0.0
            pasos, recogidas_ilegales, entregas_ilegales = 0, 0, 0
            while not (terminado or truncado):
                accion = politica(estado)
                observacion, recompensa, terminado, truncado, _ = env.step(accion)
                estado = int(codificar_estado(observacion))
                recompensa_total += float(recompensa)
                pasos += 1
                if recompensa == -10:
                    recogidas_ilegales += int(accion == 4)
                    entregas_ilegales += int(accion == 5)
            resumen = {
                "recompensa": recompensa_total, "pasos": pasos,
                "terminado": bool(terminado), "truncado": bool(truncado),
                "ultima_recompensa": float(recompensa),
                "recogidas_ilegales": recogidas_ilegales, "entregas_ilegales": entregas_ilegales,
            }
            filas.append({"semilla": int(semilla), **resumen, "exito": bool(es_exito(resumen))})
    finally:
        env.close()
    detalle = pd.DataFrame(filas)
    exitosos = detalle.loc[detalle["exito"], "pasos"]
    q_sin_cambios = None
    if Q_vigilada is not None:
        q_sin_cambios = hash_antes == hashlib.sha256(Q_vigilada.tobytes()).digest()
    metricas = {
        "agente": nombre_agente, "entorno": entorno, "episodios": len(semillas),
        "semillas": {"inicio": int(min(semillas)), "fin": int(max(semillas))},
        "recompensa_media": float(detalle["recompensa"].mean()),
        # Desviación poblacional de todos los episodios evaluados (ddof=0).
        "recompensa_std": float(detalle["recompensa"].std(ddof=0)),
        "tasa_exito": float(detalle["exito"].mean()),
        "pasos_medios": float(detalle["pasos"].mean()),
        "pasos_medios_exitosos": None if exitosos.empty else float(exitosos.mean()),
        "recogidas_ilegales_total": int(detalle["recogidas_ilegales"].sum()),
        "entregas_ilegales_total": int(detalle["entregas_ilegales"].sum()),
        "q_sin_cambios": q_sin_cambios,
    }
    return metricas, detalle


def comparar_agentes(metricas: list[dict]) -> pd.DataFrame:
    """Tabla lado a lado (una columna por agente) con los indicadores de R-4.7-c/d."""
    campos = {
        "recompensa_media": "Recompensa promedio",
        "recompensa_std": "Desviación estándar de recompensas",
        "tasa_exito": "Tasa de éxito (proporción)",
        "pasos_medios": "Pasos promedio",
        "pasos_medios_exitosos": "Pasos promedio en episodios exitosos",
        "recogidas_ilegales_total": "Recogidas penalizadas (total)",
        "entregas_ilegales_total": "Entregas penalizadas (total)",
        "q_sin_cambios": "Q sin cambios",
    }
    filas = [[registro[campo] for campo in campos] for registro in metricas]
    return pd.DataFrame(filas, index=[registro["agente"] for registro in metricas],
                        columns=list(campos.values())).T


# =========================================================== 4. Experimentos (P3-04)
def ejecutar_experimentos(
    fn_entrenar: Callable[[dict], Any],
    config_base: dict,
    variantes: list[dict],
) -> dict[str, Any]:
    """Entrena la base y cada variante (config_base actualizada con ``variante["cambios"]``
    y ``nombre`` = variante["nombre"]). Devuelve {"base": res, "<nombre>": res, ...}."""
    import copy

    nombres = ["base"]
    for variante in variantes:
        nombre = variante["nombre"]
        if not nombre or nombre in nombres:
            raise ValueError("Cada variante debe tener un nombre único y distinto de 'base'.")
        nombres.append(nombre)
    # Cada llamada recibe su propia copia, incluidos los parámetros anidados.
    print("Entrenando base")
    resultados = {"base": fn_entrenar(copy.deepcopy(config_base))}
    for variante in variantes:
        config = copy.deepcopy(config_base)
        config.update(copy.deepcopy(variante["cambios"]))
        config["nombre"] = variante["nombre"]
        print(f"Entrenando {variante['nombre']}")
        resultados[variante["nombre"]] = fn_entrenar(config)
    return resultados


def comparar_experimentos(resultados: dict[str, Any], ventana: int = 100, metrica: str = "recompensa") -> Figure:
    """Curvas de media móvil de ``metrica`` superpuestas, una por configuración (R-4.6-b)."""
    import matplotlib.pyplot as plt

    if not resultados or "base" not in resultados:
        raise ValueError("Los resultados deben incluir la configuración base.")
    config_base = resultados["base"].config
    figura, ax = plt.subplots()
    for nombre, resultado in resultados.items():
        cambios = ", ".join(f"{clave}={valor}" for clave, valor in resultado.config.items()
                            if clave != "nombre" and config_base.get(clave) != valor)
        etiqueta = f"{nombre}: {cambios}" if cambios else nombre
        ax.plot(resultado.historial["episodio"], media_movil(resultado.historial[metrica], ventana),
                label=etiqueta)
    etiquetas = {"recompensa": "Recompensa acumulada", "pasos": "Duración (pasos)",
                 "exito": "Tasa de éxito (proporción)"}
    ax.set(title=f"Comparación de experimentos · media móvil ({ventana})", xlabel="Episodio",
           ylabel=etiquetas.get(metrica, metrica))
    ax.legend()
    return figura


def resumen_experimentos(resultados: dict[str, Any], umbral: float, ventana: int = 100, ultimos: int = 100) -> pd.DataFrame:
    """Una fila por configuración: cambio, episodio_umbral (velocidad), media_final,
    std_final (estabilidad), tasa_exito_final."""
    if not resultados or "base" not in resultados:
        raise ValueError("Los resultados deben incluir la configuración base.")
    if not isinstance(ultimos, int) or ultimos < 1:
        raise ValueError("ultimos debe ser un entero positivo.")
    config_base = resultados["base"].config
    filas = []
    for nombre, resultado in resultados.items():
        historial = resultado.historial
        tendencia = media_movil(historial["recompensa"], ventana)
        alcanzados = historial.loc[tendencia >= umbral, "episodio"]
        finales = historial.tail(ultimos)
        cambios = ", ".join(f"{clave}={valor}" for clave, valor in resultado.config.items()
                            if clave != "nombre" and config_base.get(clave) != valor)
        filas.append({
            "cambio": cambios or "Sin cambios",
            "episodio_umbral": np.nan if alcanzados.empty else int(alcanzados.iloc[0]),
            "media_final": float(finales["recompensa"].mean()),
            "std_final": float(finales["recompensa"].std(ddof=0)),
            "tasa_exito_final": float(finales["exito"].mean()),
        })
    tabla = pd.DataFrame(filas, index=list(resultados))
    tabla.index.name = "configuracion"
    return tabla


# ========================================================= 5. Demostración (P3-05)
def demostrar_episodios(
    crear_env_render: Callable[[], Any],
    Q: np.ndarray,
    codificar_estado: Callable[[Any], int],
    semillas: Sequence[int],
    nombres_acciones: list[str],
    max_fotogramas: int = 600,
    es_exito: Callable[[dict], bool] | None = None,
) -> list[dict]:
    """Un episodio greedy por semilla con render rgb_array (R-4.8-a/b).

    Devuelve [{"semilla", "exito", "recompensa", "pasos", "gif_bytes", "seguimiento"}],
    donde ``seguimiento`` es un DataFrame con columnas: paso, estado, Q_<accion> (una por
    acción), accion_elegida, recompensa, terminado, truncado. No descarta fallidos.
    ``exito`` se calcula con ``es_exito`` (mismo resumen que en evaluar_politica); si es
    None, queda como None.
    Si se limita la animación, se muestrean imágenes conservando inicio y final;
    el seguimiento siempre contiene todos los pasos del episodio.
    """
    import hashlib
    import io
    import math
    from PIL import Image

    if not isinstance(max_fotogramas, int) or max_fotogramas < 2:
        raise ValueError("max_fotogramas debe ser un entero mayor o igual a 2.")
    politica = politica_greedy(Q)
    if len(nombres_acciones) != Q.shape[1] or len(set(nombres_acciones)) != len(nombres_acciones):
        raise ValueError("Debe haber un nombre único por acción de Q.")
    hash_antes = hashlib.sha256(Q.tobytes()).digest()
    resultados = []
    env = crear_env_render()
    try:
        if env.action_space.n != Q.shape[1]:
            raise ValueError("Las acciones del entorno deben coincidir con las columnas de Q.")
        limite = env.spec.max_episode_steps
        intervalo = max(1, math.ceil(limite / (max_fotogramas - 1))) if limite else 1
        ms_por_paso = 400 if env.spec.id == "Taxi-v4" else 50
        for semilla in semillas:
            observacion, _ = env.reset(seed=int(semilla))
            estado = int(codificar_estado(observacion))
            fotogramas = [Image.fromarray(env.render())]
            pasos_fotogramas = [0]
            seguimiento = []
            terminado = truncado = False
            recompensa_total = 0.0
            pasos, recogidas_ilegales, entregas_ilegales = 0, 0, 0
            while not (terminado or truncado):
                valores_q = Q[estado].copy()
                accion = politica(estado)
                observacion, recompensa, terminado, truncado, _ = env.step(accion)
                pasos += 1
                recompensa_total += float(recompensa)
                if recompensa == -10:
                    recogidas_ilegales += int(accion == 4)
                    entregas_ilegales += int(accion == 5)
                seguimiento.append({
                    "paso": pasos, "estado": estado,
                    **{f"Q_{nombre}": float(valor) for nombre, valor in zip(nombres_acciones, valores_q)},
                    "accion_elegida": accion, "recompensa": float(recompensa),
                    "terminado": bool(terminado), "truncado": bool(truncado),
                })
                if pasos % intervalo == 0 or terminado or truncado:
                    imagen = Image.fromarray(env.render())
                    if len(fotogramas) < max_fotogramas:
                        fotogramas.append(imagen)
                        pasos_fotogramas.append(pasos)
                    elif terminado or truncado:
                        fotogramas[-1] = imagen
                        pasos_fotogramas[-1] = pasos
                estado = int(codificar_estado(observacion))
            resumen = {
                "recompensa": recompensa_total, "pasos": pasos,
                "terminado": bool(terminado), "truncado": bool(truncado),
                "ultima_recompensa": float(recompensa),
                "recogidas_ilegales": recogidas_ilegales, "entregas_ilegales": entregas_ilegales,
            }
            # Cada imagen dura los pasos que representa, incluso al muestrear.
            duraciones = [ms_por_paso * (siguiente - actual)
                          for actual, siguiente in zip(pasos_fotogramas, pasos_fotogramas[1:])]
            duraciones.append(ms_por_paso)
            buffer = io.BytesIO()
            fotogramas[0].save(buffer, format="GIF", save_all=True, append_images=fotogramas[1:],
                               duration=duraciones, loop=0)
            resultados.append({
                "semilla": int(semilla), "exito": None if es_exito is None else bool(es_exito(resumen)),
                "recompensa": recompensa_total, "pasos": pasos,
                "gif_bytes": buffer.getvalue(), "seguimiento": pd.DataFrame(seguimiento),
            })
            if hash_antes != hashlib.sha256(Q.tobytes()).digest():
                raise RuntimeError("Q cambió durante la demostración.")
    finally:
        env.close()
    return resultados


def mostrar_gif(gif_bytes: bytes):
    """Muestra un GIF en el notebook con IPython.display.Image(data=..., format='gif')."""
    from IPython.display import Image, display

    display(Image(data=gif_bytes, format="gif"))
