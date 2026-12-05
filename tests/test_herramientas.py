"""Pruebas de datos de referencia y herramientas de trazas (issues #21 y #22)."""

import copy
import sys
from pathlib import Path

import numpy as np
import pytest

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))
from contratos import cargar_resultado, validar_config, validar_historial, validar_trazas
from herramientas_rl import (
    FILAS_TABLA_44, explicar_actualizacion, seleccionar_actualizaciones, tabla_actualizaciones,
)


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
