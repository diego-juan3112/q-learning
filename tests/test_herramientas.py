"""Pruebas de los datos de referencia para las herramientas comunes (issue #21)."""

import sys
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))
from contratos import cargar_resultado, validar_config, validar_historial, validar_trazas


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
