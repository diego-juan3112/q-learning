"""Pruebas de datos de referencia y herramientas de trazas (issues #21 y #22)."""

import copy
import io
import sys
from pathlib import Path

import numpy as np
import pytest
import pandas as pd
import matplotlib
import gymnasium as gym
from types import SimpleNamespace

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from PIL import Image

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))
from contratos import cargar_resultado, validar_config, validar_historial, validar_trazas, validar_metricas, ErrorContrato
from herramientas_rl import (
    FILAS_TABLA_44, explicar_actualizacion, seleccionar_actualizaciones, tabla_actualizaciones,
    media_movil, graficar_recompensa, graficar_pasos, graficar_exito,
    evolucion_estado, graficar_evolucion_q,
    politica_greedy, politica_aleatoria, evaluar_politica, comparar_agentes,
    ejecutar_experimentos, comparar_experimentos, resumen_experimentos,
    demostrar_episodios, mostrar_gif,
)
from contratos import ResultadoEntrenamiento


def test_fixture_taxi_cumple_contratos():
    """El fixture contiene transiciones reales válidas y copias independientes de Q."""
    carpeta = RAIZ / "tests" / "fixtures"
    resultado = cargar_resultado(carpeta, "taxi_mini")
    validar_config(resultado.config)
    validar_historial(resultado.historial)
    validar_trazas(resultado.trazas)
    assert resultado.config["entorno"] == "Taxi-v4"
    assert resultado.Q.shape == (500, 6)
    assert np.isfinite(resultado.Q).all()
    assert len(resultado.historial) == resultado.config["episodios"] == 300
    assert sorted(resultado.instantaneas) == [1, 150, 300]
    assert np.array_equal(resultado.instantaneas[300], resultado.Q)
    assert any(traza["terminado"] for traza in resultado.trazas)
    assert any(traza["truncado"] for traza in resultado.trazas)
    assert any(traza["recompensa"] == -10 for traza in resultado.trazas)
    for traza in resultado.trazas:
        assert 0 <= traza["estado"] < 500
        assert 0 <= traza["estado_siguiente"] < 500
        assert 0 <= traza["accion"] < 6
    instantaneas = list(resultado.instantaneas.values())
    for indice, instantanea in enumerate(instantaneas):
        assert instantanea.shape == resultado.Q.shape
        assert not np.shares_memory(instantanea, resultado.Q)
        for otra in instantaneas[indice + 1:]:
            assert not np.shares_memory(instantanea, otra)
    archivos = list(carpeta.glob("taxi_mini.*"))
    assert len(archivos) == 5
    assert sum(archivo.stat().st_size for archivo in archivos) < 300_000


# Casos sintéticos para comprobar la presentación; no son evidencia experimental.
def ejemplo_actualizacion():
    """Ejemplo numérico del enunciado: 2 + 0,1 × (1 + 0,95 × 4 − 2)."""
    return {
        "episodio": 1, "paso": 1, "estado": 0, "accion": 1, "estado_siguiente": 2,
        "recompensa": 1.0, "q_anterior": 2.0, "max_q_siguiente": 4.0,
        "objetivo": 4.8, "error_td": 2.8, "q_nuevo": 2.28,
        "alpha": 0.1, "gamma": 0.95, "epsilon": 0.1,
        "terminado": False, "truncado": False, "exploro": False,
        "q_fila_anterior": [0.0, 2.0],
    }


def test_explicar_ejemplo_enunciado():
    registro = ejemplo_actualizacion()
    validar_trazas([registro])
    texto = explicar_actualizacion(registro)
    assert "2 + 0,1 [1 + 0,95 × 4 − 2]" in texto
    assert "2 + 0,1 × 2,8" in texto
    assert "2,28" in texto and "+0,28" in texto
    assert "```text" in texto


def test_explicar_terminal_no_usa_futuro():
    registro = ejemplo_actualizacion()
    registro.update(terminado=True, recompensa=20.0, max_q_siguiente=None,
                    objetivo=20.0, error_td=18.0, q_nuevo=3.8)
    validar_trazas([registro])
    texto = explicar_actualizacion(registro)
    assert "Sin término futuro (episodio terminado): objetivo = r" in texto
    assert "2 + 0,1 [20 − 2]" in texto
    assert "3,8" in texto and "None" not in texto and "max Q" not in texto


def test_explicar_truncamiento_conserva_futuro():
    registro = ejemplo_actualizacion()
    registro["truncado"] = True
    texto = explicar_actualizacion(registro)
    assert "El truncamiento conserva el término futuro" in texto
    assert "0,95 × 4" in texto and "2,28" in texto


def test_explicar_negativos_y_precision():
    registro = ejemplo_actualizacion()
    registro.update(recompensa=-10.0, q_anterior=-2.0, max_q_siguiente=-4.0,
                    objetivo=-13.8, error_td=-11.8, q_nuevo=-3.18,
                    q_fila_anterior=[0.0, -2.0])
    validar_trazas([registro])
    texto = explicar_actualizacion(registro, decimales=2)
    assert "(-10) + 0,95 × (-4) − (-2)" in texto
    assert "(-3,18)" in texto and "cambio: -1,18" in texto
    assert "cambio: -1" in explicar_actualizacion(registro, decimales=0)


def test_tabla_fixture_orden_valores_y_sin_mutaciones():
    resultado = cargar_resultado(RAIZ / "tests" / "fixtures", "taxi_mini")
    antes = copy.deepcopy(resultado.trazas)
    indices = seleccionar_actualizaciones(resultado.trazas)
    tabla = tabla_actualizaciones(resultado.trazas, indices)
    assert tabla.shape == (9, 3)
    assert list(tabla.index) == FILAS_TABLA_44
    for columna, indice in enumerate(indices):
        registro = resultado.trazas[indice]
        assert tabla.columns[columna] == f"Ep. {registro['episodio']} · paso {registro['paso']}"
        assert tabla.iloc[3, columna] == str(registro["recompensa"]).replace(".", ",")
        assert tabla.iloc[8, columna] == str(registro["q_nuevo"]).replace(".", ",")
        if registro["terminado"]:
            assert tabla.iloc[5, columna] == "Sin futuro (terminado)"
        explicar_actualizacion(registro)
    assert resultado.trazas == antes


def test_seleccion_fixture_cubre_tres_casos():
    trazas = cargar_resultado(RAIZ / "tests" / "fixtures", "taxi_mini").trazas
    indices = seleccionar_actualizaciones(trazas)
    assert len(indices) == len(set(indices)) == 3
    assert all(0 <= indice < len(trazas) for indice in indices)
    assert trazas[indices[0]]["terminado"]
    assert trazas[indices[1]]["recompensa"] < -1
    assert trazas[indices[2]]["max_q_siguiente"] > 0


def test_seleccion_completa_sin_categorias_ni_repeticiones():
    trazas = [ejemplo_actualizacion() for _ in range(4)]
    for registro in trazas:
        registro["max_q_siguiente"] = 0.0
    assert seleccionar_actualizaciones(trazas) == [0, 1, 2]
    assert seleccionar_actualizaciones(trazas, n=10) == [0, 1, 2, 3]
    assert seleccionar_actualizaciones(trazas, n=0) == []
    assert seleccionar_actualizaciones([]) == []
    tabla = tabla_actualizaciones(trazas, [0, 0])
    assert tabla.shape == (9, 2)
    assert tabla.iloc[:, 0].equals(tabla.iloc[:, 1])
    assert tabla_actualizaciones([], []).shape == (9, 0)


@pytest.mark.parametrize("valor", [-1, 1.5])
def test_parametros_invalidos(valor):
    with pytest.raises(ValueError):
        seleccionar_actualizaciones([], n=valor)
    with pytest.raises(ValueError):
        explicar_actualizacion(ejemplo_actualizacion(), decimales=valor)


@pytest.mark.parametrize("indice", [-1, 1])
def test_tabla_rechaza_indices_fuera_de_rango(indice):
    with pytest.raises(IndexError):
        tabla_actualizaciones([ejemplo_actualizacion()], [indice])


def test_media_movil_valores_y_longitud():
    np.testing.assert_allclose(media_movil(np.array([2, 4, 9]), 2), [2, 3, 6.5])
    np.testing.assert_allclose(media_movil(pd.Series([2, 4, 9], index=[4, 8, 20]), 10), [2, 3, 5])
    assert media_movil(np.array([]), 2).size == 0


@pytest.mark.parametrize("ventana", [0, -1, 1.5])
def test_media_movil_rechaza_ventanas_invalidas(ventana):
    with pytest.raises(ValueError):
        media_movil(np.array([1, 2]), ventana)


@pytest.mark.parametrize("nombre", ["recompensa", "pasos", "exitosos", "exito", "q"])
@pytest.mark.parametrize("con_eje", [False, True])
def test_graficas_fixture_figura_ejes_y_datos(nombre, con_eje):
    resultado = cargar_resultado(RAIZ / "tests" / "fixtures", "taxi_mini")
    historial_antes = resultado.historial.copy(deep=True)
    instantaneas_antes = {ep: Q.copy() for ep, Q in resultado.instantaneas.items()}
    eje = plt.subplots()[1] if con_eje else None
    funciones = {
        "recompensa": lambda: graficar_recompensa(resultado.historial, ventana=20, ax=eje),
        "pasos": lambda: graficar_pasos(resultado.historial, ventana=20, ax=eje),
        "exitosos": lambda: graficar_pasos(resultado.historial, ventana=20, solo_exitosos=True, ax=eje),
        "exito": lambda: graficar_exito(resultado.historial, ventana=20, ax=eje),
        "q": lambda: graficar_evolucion_q(resultado.instantaneas, 86, [str(a) for a in range(6)], ax=eje),
    }
    figura = funciones[nombre]()
    try:
        assert isinstance(figura, Figure)
        ax = figura.axes[0]
        if con_eje:
            assert ax is eje and figura is eje.figure
        assert ax.get_title() and ax.get_xlabel() and ax.get_ylabel()
        assert ax.get_legend() is not None
        if nombre == "q":
            for accion in range(6):
                np.testing.assert_allclose(ax.lines[accion].get_ydata(),
                                           [Q[86, accion] for _, Q in sorted(resultado.instantaneas.items())])
        else:
            datos = resultado.historial
            if nombre == "exitosos":
                datos = datos.loc[datos["exito"]]
                assert "exitosos" in ax.get_title()
            columna = "exito" if nombre == "exito" else "recompensa" if nombre == "recompensa" else "pasos"
            np.testing.assert_array_equal(ax.lines[0].get_xdata(), datos["episodio"])
            np.testing.assert_allclose(ax.lines[-1].get_ydata(),
                                       datos[columna].rolling(20, min_periods=1).mean())
            if nombre == "exito":
                assert ax.get_ylim() == (0, 1)
        assert resultado.historial.equals(historial_antes)
        for ep, Q in resultado.instantaneas.items():
            np.testing.assert_array_equal(Q, instantaneas_antes[ep])
    finally:
        plt.close(figura)


def test_evolucion_ordena_instantaneas_y_marca_cambios():
    instantaneas = {30: np.array([[0., 3.]]), 1: np.array([[0., 0.]]), 10: np.array([[2., 1.]])}
    tabla = evolucion_estado(instantaneas, 0, ["izquierda", "derecha"])
    assert list(tabla.index) == [1, 10, 30]
    assert tabla.index.name == "episodio"
    assert list(tabla.columns) == ["izquierda", "derecha", "accion_preferida"]
    assert tabla["accion_preferida"].tolist() == ["izquierda", "izquierda", "derecha"]
    np.testing.assert_array_equal(tabla["derecha"], [0, 1, 3])
    figura = graficar_evolucion_q(instantaneas, 0, ["izquierda", "derecha"], titulo="Título propio")
    try:
        eje = figura.axes[0]
        assert eje.get_title() == "Título propio"
        assert len(eje.lines) == 3
        np.testing.assert_array_equal(eje.lines[2].get_xdata(), [30, 30])
        assert eje.lines[0].get_color() == "C0" and eje.lines[1].get_color() == "C1"
    finally:
        plt.close(figura)


def test_pasos_sin_exitos_y_evolucion_vacia():
    historial = pd.DataFrame({"episodio": [1, 2], "pasos": [200, 200], "exito": [False, False]})
    figura = graficar_pasos(historial, solo_exitosos=True, titulo="Sin éxitos")
    try:
        assert figura.axes[0].get_title() == "Sin éxitos"
        assert len(figura.axes[0].lines[0].get_xdata()) == 0
    finally:
        plt.close(figura)
    assert evolucion_estado({}, 0, ["a", "b"]).shape == (0, 3)


@pytest.mark.parametrize("estado", [-1, 1])
def test_evolucion_rechaza_estado_fuera_de_rango(estado):
    with pytest.raises(IndexError):
        evolucion_estado({1: np.zeros((1, 2))}, estado, ["a", "b"])


def test_evolucion_rechaza_nombres_incompatibles():
    with pytest.raises(ValueError):
        evolucion_estado({1: np.zeros((1, 2))}, 0, ["a"])


def test_politicas_acciones_validas_empates_y_reproducibilidad():
    Q = np.array([[3., 3.], [-4., -1.]])
    antes = Q.copy()
    greedy = politica_greedy(Q)
    assert [greedy(s) for s in [0, 1, 0]] == [0, 1, 0]
    np.testing.assert_array_equal(Q, antes)
    primera, segunda = politica_aleatoria(6, 42), politica_aleatoria(6, 42)
    acciones = [primera(0) for _ in range(200)]
    assert acciones == [segunda(0) for _ in range(200)]
    assert set(acciones) == set(range(6))
    with pytest.raises(IndexError):
        greedy(-1)
    with pytest.raises(IndexError):
        greedy(2)
    with pytest.raises(ValueError):
        politica_greedy(np.zeros((0, 2)))
    with pytest.raises(ValueError):
        politica_aleatoria(0, 42)


def test_evaluacion_taxi_fixture_reproducible_y_semillas_compartidas():
    resultado = cargar_resultado(RAIZ / "tests" / "fixtures", "taxi_mini")
    semillas = range(10_000, 10_100)
    exito = lambda ep: ep["terminado"] and ep["ultima_recompensa"] == 20
    crear_env = lambda: gym.make("Taxi-v4")
    antes = resultado.Q.copy()
    parametros = (crear_env, politica_greedy(resultado.Q), semillas, int, exito, "q_learning", resultado.Q)
    metricas, detalle = evaluar_politica(*parametros)
    repetidas, detalle_repetido = evaluar_politica(*parametros)
    validar_metricas(metricas)
    assert metricas == repetidas and detalle.equals(detalle_repetido)
    assert metricas["q_sin_cambios"] is True
    assert detalle["semilla"].tolist() == list(semillas)
    assert metricas["semillas"] == {"inicio": 10000, "fin": 10099}
    np.testing.assert_array_equal(resultado.Q, antes)
    aleatorio, azar = evaluar_politica(crear_env, politica_aleatoria(6, 42), semillas, int, exito, "aleatorio")
    repetido, azar_repetido = evaluar_politica(crear_env, politica_aleatoria(6, 42), semillas, int, exito, "aleatorio")
    validar_metricas(aleatorio)
    assert aleatorio == repetido and azar.equals(azar_repetido)
    assert aleatorio["q_sin_cambios"] is None
    assert azar["semilla"].tolist() == detalle["semilla"].tolist()
    assert aleatorio["recogidas_ilegales_total"] == int(azar["recogidas_ilegales"].sum())
    assert aleatorio["entregas_ilegales_total"] == int(azar["entregas_ilegales"].sum())
    tabla = comparar_agentes([metricas, aleatorio])
    assert list(tabla.columns) == ["q_learning", "aleatorio"]
    assert tabla.loc["Recompensa promedio", "q_learning"] == metricas["recompensa_media"]
    assert tabla.loc["Pasos promedio en episodios exitosos", "aleatorio"] == aleatorio["pasos_medios_exitosos"]
    assert tabla.loc["Q sin cambios", "q_learning"] is True


def test_evaluacion_cartpole_sin_metricas_ilegales():
    Q = np.array([[0., 1.], [1., 0.]])
    metricas, detalle = evaluar_politica(
        lambda: gym.make("CartPole-v1"), politica_greedy(Q), range(10000, 10100),
        lambda obs: int(obs[2] >= 0),
        lambda ep: ep["pasos"] == 500 and not ep["terminado"], "q_learning", Q,
    )
    validar_metricas(metricas)
    assert metricas["entorno"] == "CartPole-v1"
    assert metricas["q_sin_cambios"] is True
    assert metricas["recogidas_ilegales_total"] == metricas["entregas_ilegales_total"] == 0
    np.testing.assert_array_equal(detalle["recompensa"], detalle["pasos"])


class EntornoMetricasPrueba:
    """Caso sintético: semillas pares entregan; impares truncan (no es evidencia académica)."""
    spec = SimpleNamespace(id="Taxi-v4")

    def __init__(self):
        self.cerrado = False

    def reset(self, seed=None):
        self.paso = 0
        self.entrega = seed % 2 == 0
        return 0, {}

    def step(self, accion):
        self.paso += 1
        if self.entrega:
            recompensa = 20.0 if self.paso == 3 else -10.0
            return self.paso, recompensa, self.paso == 3, False, {}
        return self.paso, -1.0, False, self.paso == 2, {}

    def close(self):
        self.cerrado = True


def test_metricas_con_valores_conocidos_y_deteccion_de_mutaciones():
    env = EntornoMetricasPrueba()
    Q = np.zeros((4, 6))
    metricas, detalle = evaluar_politica(
        lambda: env, lambda s: [4, 5, 0][s], range(10000, 10100), int,
        lambda ep: ep["terminado"] and ep["ultima_recompensa"] == 20, "q_learning", Q,
    )
    validar_metricas(metricas)
    assert env.cerrado
    assert metricas["recompensa_media"] == -1
    assert metricas["recompensa_std"] == 1
    assert metricas["tasa_exito"] == 0.5
    assert metricas["pasos_medios"] == 2.5
    assert metricas["pasos_medios_exitosos"] == 3
    assert metricas["recogidas_ilegales_total"] == metricas["entregas_ilegales_total"] == 50
    assert detalle["terminado"].sum() == detalle["truncado"].sum() == 50

    def politica_modifica_q(estado):
        Q[0, 0] += 1
        return 0

    alteradas, _ = evaluar_politica(
        EntornoMetricasPrueba, politica_modifica_q, range(10000, 10100), int,
        lambda ep: False, "q_learning", Q,
    )
    assert alteradas["q_sin_cambios"] is False
    assert alteradas["pasos_medios_exitosos"] is None
    with pytest.raises(ErrorContrato):
        validar_metricas(alteradas)


def test_evaluacion_cierra_entorno_ante_error():
    env = EntornoMetricasPrueba()

    def politica_falla(estado):
        raise RuntimeError("Fallo controlado de la política")

    with pytest.raises(RuntimeError, match="Fallo controlado"):
        evaluar_politica(lambda: env, politica_falla, range(10000, 10100), int, lambda ep: False, "aleatorio")
    assert env.cerrado


@pytest.mark.parametrize("semillas", [[], range(99), [1.5] * 100])
def test_evaluacion_rechaza_semillas_invalidas(semillas):
    with pytest.raises(ValueError):
        evaluar_politica(EntornoMetricasPrueba, lambda s: 0, semillas, int, lambda ep: False, "aleatorio")


def test_experimentos_configuraciones_independientes_y_progreso(capsys):
    base = {"nombre": "base", "alpha": 0.1, "gamma": 0.95, "semilla": 42,
            "discretizacion": {"bins": [2, 2, 2, 2]}}
    variantes = [{"nombre": "alpha_alto", "cambios": {"alpha": 0.5}},
                 {"nombre": "gamma_bajo", "cambios": {"gamma": 0.6}}]
    entradas = copy.deepcopy((base, variantes))
    recibidas = []

    def entrenamiento_prueba(config):
        recibidas.append(config)
        config["discretizacion"]["bins"][0] = 3
        return ResultadoEntrenamiento(np.zeros((2, 2)), pd.DataFrame(), config=config)

    resultados = ejecutar_experimentos(entrenamiento_prueba, base, variantes)
    assert (base, variantes) == entradas
    assert list(resultados) == ["base", "alpha_alto", "gamma_bajo"]
    assert [c["alpha"] for c in recibidas] == [0.1, 0.5, 0.1]
    assert [c["gamma"] for c in recibidas] == [0.95, 0.95, 0.6]
    assert [c["semilla"] for c in recibidas] == [42, 42, 42]
    assert [c["nombre"] for c in recibidas] == list(resultados)
    for i, config in enumerate(recibidas):
        for otra in recibidas[i + 1:]:
            assert config is not otra
            assert config["discretizacion"] is not otra["discretizacion"]
    assert not np.shares_memory(resultados["base"].Q, resultados["alpha_alto"].Q)
    assert capsys.readouterr().out.splitlines() == ["Entrenando base", "Entrenando alpha_alto", "Entrenando gamma_bajo"]


@pytest.mark.parametrize("nombres", [["base"], ["a", "a"], [""]])
def test_experimentos_rechaza_nombres_antes_de_entrenar(nombres):
    llamadas = []
    with pytest.raises(ValueError):
        ejecutar_experimentos(lambda config: llamadas.append(config), {},
                              [{"nombre": n, "cambios": {}} for n in nombres])
    assert llamadas == []


def test_resumen_experimentos_valores_exactos_y_grafica():
    base = ResultadoEntrenamiento(np.zeros((1, 2)), pd.DataFrame({
        "episodio": [1, 2, 3, 4], "recompensa": [1., 3., 5., 7.],
        "pasos": [1, 3, 5, 7], "exito": [False, False, True, True],
    }, index=[10, 20, 30, 40]), config={"nombre": "base", "alpha": 0.1})
    variante = ResultadoEntrenamiento(np.zeros((1, 2)), pd.DataFrame({
        "episodio": [1, 2, 3, 4], "recompensa": [-1., -1., -1., -1.],
        "pasos": [2, 2, 2, 2], "exito": [False] * 4,
    }), config={"nombre": "alpha_alto", "alpha": 0.5})
    resultados = {"base": base, "alpha_alto": variante}
    tabla = resumen_experimentos(resultados, umbral=4, ventana=2, ultimos=2)
    assert list(tabla.columns) == ["cambio", "episodio_umbral", "media_final", "std_final", "tasa_exito_final"]
    assert tabla.loc["base", "episodio_umbral"] == 3
    assert np.isnan(tabla.loc["alpha_alto", "episodio_umbral"])
    assert tabla.loc["base", "media_final"] == 6
    assert tabla.loc["base", "std_final"] == 1
    assert tabla.loc["base", "tasa_exito_final"] == 1
    assert tabla.loc["alpha_alto", "media_final"] == -1
    assert tabla.loc["alpha_alto", "std_final"] == 0
    assert tabla.loc["alpha_alto", "tasa_exito_final"] == 0
    assert tabla.loc["alpha_alto", "cambio"] == "alpha=0.5"
    # El umbral incluye igualdad; una cola mayor que el historial usa todos sus datos.
    tabla_completa = resumen_experimentos(resultados, umbral=1, ventana=2, ultimos=100)
    assert tabla_completa.loc["base", "episodio_umbral"] == 1
    assert tabla_completa.loc["base", "media_final"] == 4
    assert tabla_completa.loc["base", "tasa_exito_final"] == 0.5
    assert resumen_experimentos(resultados, 0, ultimos=1).loc["base", "std_final"] == 0
    figura = comparar_experimentos(resultados, ventana=2)
    try:
        ax = figura.axes[0]
        assert ax.get_title() and ax.get_xlabel() and ax.get_ylabel()
        assert [t.get_text() for t in ax.get_legend().get_texts()] == ["base", "alpha_alto: alpha=0.5"]
        np.testing.assert_allclose(ax.lines[0].get_ydata(), [1, 2, 4, 6])
        np.testing.assert_allclose(ax.lines[1].get_ydata(), [-1, -1, -1, -1])
    finally:
        plt.close(figura)
    figura = comparar_experimentos(resultados, ventana=2, metrica="pasos")
    try:
        assert figura.axes[0].get_ylabel() == "Duración (pasos)"
        np.testing.assert_allclose(figura.axes[0].lines[1].get_ydata(), [2, 2, 2, 2])
    finally:
        plt.close(figura)


@pytest.mark.parametrize("resultados", [{}, {"variante": None}])
def test_comparacion_requiere_base(resultados):
    with pytest.raises(ValueError):
        comparar_experimentos(resultados)
    with pytest.raises(ValueError):
        resumen_experimentos(resultados, 0)


@pytest.mark.parametrize("ultimos", [0, -1, 1.5])
def test_resumen_rechaza_cola_invalida(ultimos):
    with pytest.raises(ValueError):
        resumen_experimentos({"base": None}, 0, ultimos=ultimos)


class EntornoDemoPrueba(EntornoMetricasPrueba):
    """Render sintético con un color distinto por paso para comprobar inicio y final."""
    spec = SimpleNamespace(id="Taxi-v4", max_episode_steps=3)
    action_space = gym.spaces.Discrete(6)

    def render(self):
        return np.full((8, 8, 3), self.paso * 50, dtype=np.uint8)


def test_demo_no_corta_episodios_y_conserva_inicio_final_en_memoria(monkeypatch):
    env = EntornoDemoPrueba()
    Q = np.zeros((4, 6))
    Q[0, 4], Q[1, 5], Q[2, 0] = 1, 1, 1
    antes = Q.copy()
    nombres = [str(a) for a in range(6)]
    guardar_original = Image.Image.save
    destinos = []

    def guardar_en_memoria(imagen, destino, *args, **kwargs):
        assert isinstance(destino, io.BytesIO)
        destinos.append(destino)
        return guardar_original(imagen, destino, *args, **kwargs)

    monkeypatch.setattr(Image.Image, "save", guardar_en_memoria)
    resultados = demostrar_episodios(lambda: env, Q, int, [10000, 10001], nombres,
                                     max_fotogramas=2,
                                     es_exito=lambda ep: ep["terminado"] and ep["ultima_recompensa"] == 20)
    assert env.cerrado and len(destinos) == 2
    assert [r["semilla"] for r in resultados] == [10000, 10001]
    assert [r["exito"] for r in resultados] == [True, False]
    assert [r["pasos"] for r in resultados] == [3, 2]
    assert [r["recompensa"] for r in resultados] == [0, -2]
    for resultado in resultados:
        tabla = resultado["seguimiento"]
        assert list(tabla.columns) == ["paso", "estado", *[f"Q_{a}" for a in nombres],
                                       "accion_elegida", "recompensa", "terminado", "truncado"]
        assert tabla["paso"].tolist() == list(range(1, resultado["pasos"] + 1))
        for _, fila in tabla.iterrows():
            np.testing.assert_array_equal(fila[[f"Q_{a}" for a in nombres]].to_numpy(),
                                          Q[int(fila["estado"])])
            assert fila["accion_elegida"] == np.argmax(Q[int(fila["estado"])])
        assert resultado["gif_bytes"].startswith(b"GIF8")
        with Image.open(io.BytesIO(resultado["gif_bytes"])) as gif:
            assert gif.n_frames == 2
            assert np.array(gif.convert("RGB"))[0, 0, 0] == 0
            gif.seek(1)
            assert np.array(gif.convert("RGB"))[0, 0, 0] == resultado["pasos"] * 50
            duracion = gif.info["duration"]
            gif.seek(0)
            assert gif.info["duration"] + duracion == 400 * (resultado["pasos"] + 1)
    np.testing.assert_array_equal(Q, antes)


@pytest.mark.parametrize("entorno", ["Taxi-v4", "CartPole-v1"])
def test_demo_render_real_ambos_entornos(entorno):
    if entorno == "Taxi-v4":
        Q = cargar_resultado(RAIZ / "tests" / "fixtures", "taxi_mini").Q
        codificar = int
    else:
        Q = np.zeros((2, 2))
        codificar = lambda obs: int(obs[2] >= 0)
    antes = Q.copy()
    resultados = demostrar_episodios(lambda: gym.make(entorno, render_mode="rgb_array"),
                                     Q, codificar, [2026, 2027],
                                     [str(a) for a in range(Q.shape[1])], max_fotogramas=8)
    assert len(resultados) == 2
    for resultado in resultados:
        tabla = resultado["seguimiento"]
        assert resultado["exito"] is None
        assert len(tabla) == resultado["pasos"]
        assert tabla.iloc[-1]["terminado"] or tabla.iloc[-1]["truncado"]
        assert resultado["recompensa"] == tabla["recompensa"].sum()
        with Image.open(io.BytesIO(resultado["gif_bytes"])) as gif:
            assert gif.format == "GIF" and 1 <= gif.n_frames <= 8
    np.testing.assert_array_equal(Q, antes)


def test_demo_cierra_entorno_ante_error_y_detecta_cambios():
    env = EntornoDemoPrueba()

    def codificar_falla(obs):
        raise RuntimeError("Fallo controlado")

    with pytest.raises(RuntimeError, match="Fallo controlado"):
        demostrar_episodios(lambda: env, np.zeros((4, 6)), codificar_falla, [2026], [str(a) for a in range(6)])
    assert env.cerrado
    env = EntornoDemoPrueba()
    Q = np.zeros((4, 6))

    def exito_modifica_q(resumen):
        Q[0, 0] = 99
        return False

    with pytest.raises(RuntimeError, match="Q cambió"):
        demostrar_episodios(lambda: env, Q, int, [2026], [str(a) for a in range(6)], es_exito=exito_modifica_q)
    assert env.cerrado


@pytest.mark.parametrize("limite", [0, 1, -1, 2.5])
def test_demo_rechaza_limites_invalidos(limite):
    with pytest.raises(ValueError):
        demostrar_episodios(EntornoDemoPrueba, np.zeros((4, 6)), int, [2026],
                            [str(a) for a in range(6)], max_fotogramas=limite)


def test_demo_rechaza_nombres_y_acciones_incompatibles():
    with pytest.raises(ValueError):
        demostrar_episodios(EntornoDemoPrueba, np.zeros((4, 6)), int, [2026], ["a"] * 6)
    env = EntornoDemoPrueba()
    with pytest.raises(ValueError):
        demostrar_episodios(lambda: env, np.zeros((4, 2)), int, [2026], ["a", "b"])
    assert env.cerrado


def test_mostrar_gif_presenta_imagen(monkeypatch):
    import IPython.display
    imagen = io.BytesIO()
    Image.new("RGB", (2, 2)).save(imagen, format="GIF")
    mostrados = []
    monkeypatch.setattr(IPython.display, "display", mostrados.append)
    mostrar_gif(imagen.getvalue())
    assert len(mostrados) == 1
    assert isinstance(mostrados[0], IPython.display.Image)
    assert mostrados[0].format == "gif" and mostrados[0].data == imagen.getvalue()
