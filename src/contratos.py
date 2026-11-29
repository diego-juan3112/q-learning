"""Contratos de datos del proyecto (ver contracts/).

Este módulo define:
- ``ResultadoEntrenamiento``: lo que devuelve ``entrenar_qlearning`` (contrato 10).
- Validadores ``validar_*``: verifican que tus datos cumplen los JSON Schema de
  ``contracts/schemas`` y, en el caso de las trazas, que la aritmética de cada
  actualización de Q es correcta.
- ``guardar_resultado`` / ``cargar_resultado``: formato fijo de ``resultados/`` (contrato 50).

Se usa igual desde los notebooks (``sys.path.insert(0, "../src")``) que pegado con
``%load ../src/contratos.py`` en la versión final autocontenida. Si los schemas no se
encuentran (por ejemplo, el notebook se abre fuera del repositorio), la validación por
schema se omite con un aviso, pero las comprobaciones aritméticas siguen funcionando.
"""

from __future__ import annotations

import json
import math
import warnings
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

__all__ = [
    "ErrorContrato",
    "ResultadoEntrenamiento",
    "validar_config",
    "validar_trazas",
    "validar_historial",
    "validar_metricas",
    "validar_experimentos",
    "guardar_resultado",
    "cargar_resultado",
    "TOLERANCIA",
]

TOLERANCIA = 1e-9


class ErrorContrato(ValueError):
    """Los datos no cumplen el contrato. El mensaje explica qué y dónde."""


@dataclass
class ResultadoEntrenamiento:
    """Salida de ``entrenar_qlearning`` (contracts/10_api_entrenamiento.md)."""

    Q: np.ndarray
    historial: pd.DataFrame
    trazas: list[dict] = field(default_factory=list)
    instantaneas: dict[int, np.ndarray] = field(default_factory=dict)
    config: dict = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.Q, np.ndarray) or self.Q.ndim != 2:
            raise ErrorContrato("Q debe ser un np.ndarray 2D con forma (n_estados, n_acciones).")


# --------------------------------------------------------------------------- schemas
def _ruta_schemas() -> Path | None:
    candidatos: list[Path] = []
    try:
        candidatos.append(Path(__file__).resolve().parent.parent / "contracts" / "schemas")
    except NameError:  # pegado con %load dentro de un notebook
        pass
    cwd = Path.cwd()
    candidatos += [cwd / "contracts" / "schemas", cwd.parent / "contracts" / "schemas"]
    for ruta in candidatos:
        if (ruta / "registro_traza.schema.json").exists():
            return ruta
    return None


_VALIDADORES: dict[str, Any] | None = None


def _validadores() -> dict[str, Any]:
    """Carga los schemas una sola vez. Devuelve {} si no hay schemas o jsonschema."""
    global _VALIDADORES
    if _VALIDADORES is not None:
        return _VALIDADORES
    _VALIDADORES = {}
    ruta = _ruta_schemas()
    try:
        from jsonschema import Draft202012Validator
        from referencing import Registry, Resource
    except ImportError:
        warnings.warn("jsonschema no está instalado: se omite la validación por schema.")
        return _VALIDADORES
    if ruta is None:
        warnings.warn("No se encontró contracts/schemas: se omite la validación por schema.")
        return _VALIDADORES
    schemas = {p.name: json.loads(p.read_text(encoding="utf-8")) for p in ruta.glob("*.schema.json")}
    registro = Registry().with_resources(
        (nombre, Resource.from_contents(s)) for nombre, s in schemas.items()
    )
    for nombre, s in schemas.items():
        clave = nombre.replace(".schema.json", "")
        _VALIDADORES[clave] = Draft202012Validator(s, registry=registro)
    return _VALIDADORES


def _validar_schema(nombre: str, dato: Any, contexto: str) -> None:
    validador = _validadores().get(nombre)
    if validador is None:
        return
    errores = sorted(validador.iter_errors(dato), key=lambda e: list(e.path))
    if errores:
        detalle = "; ".join(
            f"{'/'.join(map(str, e.path)) or '(raíz)'}: {e.message}" for e in errores[:5]
        )
        raise ErrorContrato(f"{contexto} no cumple {nombre}.schema.json → {detalle}")


def _a_python(valor: Any) -> Any:
    """Convierte tipos de numpy a tipos nativos para validar y serializar."""
    if isinstance(valor, dict):
        return {k: _a_python(v) for k, v in valor.items()}
    if isinstance(valor, (list, tuple)):
        return [_a_python(v) for v in valor]
    if isinstance(valor, np.ndarray):
        return valor.tolist()
    if isinstance(valor, np.generic):
        return valor.item()
    return valor


# ------------------------------------------------------------------------ validadores
def validar_config(config: dict) -> None:
    """Valida una configuración de entrenamiento (schemas/config_entrenamiento)."""
    config = _a_python(config)
    _validar_schema("config_entrenamiento", config, "La configuración")
    if config["epsilon_minimo"] > config["epsilon_inicial"]:
        raise ErrorContrato("epsilon_minimo no puede ser mayor que epsilon_inicial.")
    if config["entorno"] == "CartPole-v1" and not config.get("discretizacion"):
        raise ErrorContrato("En CartPole-v1 la config debe incluir 'discretizacion' (bins y límites).")
    if 1 not in config["episodios_instantanea"] or config["episodios"] not in config["episodios_instantanea"]:
        raise ErrorContrato("episodios_instantanea debe incluir el primer (1) y el último episodio.")


def validar_trazas(trazas: list[dict]) -> None:
    """Valida cada registro de traza y comprueba la aritmética de Q-learning."""
    if not trazas:
        raise ErrorContrato("La lista de trazas está vacía: revisa config['episodios_traza'].")
    for i, reg in enumerate(trazas):
        reg = _a_python(reg)
        contexto = f"La traza #{i} (episodio {reg.get('episodio')}, paso {reg.get('paso')})"
        _validar_schema("registro_traza", reg, contexto)
        if reg["terminado"]:
            if reg["max_q_siguiente"] is not None:
                raise ErrorContrato(f"{contexto}: si terminado=True, max_q_siguiente debe ser None (no hay futuro).")
            objetivo = reg["recompensa"]
        else:
            if reg["max_q_siguiente"] is None:
                raise ErrorContrato(f"{contexto}: si no terminó (aunque esté truncado) max_q_siguiente no puede ser None.")
            objetivo = reg["recompensa"] + reg["gamma"] * reg["max_q_siguiente"]
        error = objetivo - reg["q_anterior"]
        q_nuevo = reg["q_anterior"] + reg["alpha"] * error
        for campo, esperado in (("objetivo", objetivo), ("error_td", error), ("q_nuevo", q_nuevo)):
            if not math.isclose(reg[campo], esperado, rel_tol=1e-7, abs_tol=TOLERANCIA):
                raise ErrorContrato(f"{contexto}: {campo}={reg[campo]} pero debería ser {esperado}.")
        if not math.isclose(reg["q_fila_anterior"][reg["accion"]], reg["q_anterior"], abs_tol=TOLERANCIA):
            raise ErrorContrato(f"{contexto}: q_fila_anterior[accion] no coincide con q_anterior.")


def validar_historial(historial: pd.DataFrame) -> None:
    """Valida el DataFrame de historial (una fila por episodio)."""
    if not isinstance(historial, pd.DataFrame) or historial.empty:
        raise ErrorContrato("El historial debe ser un DataFrame no vacío.")
    filas = historial.to_dict(orient="records")
    for i, fila in enumerate(filas):
        _validar_schema("fila_historial", _a_python(fila), f"La fila {i} del historial")
    episodios = historial["episodio"].to_numpy()
    if not np.array_equal(episodios, np.arange(1, len(episodios) + 1)):
        raise ErrorContrato("La columna 'episodio' debe ser 1, 2, 3, … sin huecos.")


def validar_metricas(metricas: dict) -> None:
    """Valida las métricas de evaluación de un agente (sección 4.7)."""
    metricas = _a_python(metricas)
    _validar_schema("metricas_evaluacion", metricas, f"Las métricas de '{metricas.get('agente')}'")
    if metricas.get("agente") != "aleatorio" and metricas.get("q_sin_cambios") is not True:
        raise ErrorContrato("El agente entrenado debe evaluarse sin modificar Q (q_sin_cambios=True).")


def validar_experimentos(plan: dict) -> None:
    """Valida configs/<entorno>_experimentos.json."""
    plan = _a_python(plan)
    _validar_schema("experimentos", plan, "El plan de experimentos")
    validar_config(plan["base"])
    for v in plan["variantes"]:
        desconocidas = set(v["cambios"]) - set(plan["base"]) - {"alpha_minimo", "decaimiento_alpha", "discretizacion", "max_pasos_episodio"}
        if desconocidas:
            raise ErrorContrato(f"La variante '{v['nombre']}' cambia claves desconocidas: {sorted(desconocidas)}")
        if len(v["cambios"]) > 1:
            warnings.warn(f"La variante '{v['nombre']}' cambia {len(v['cambios'])} hiperparámetros; se recomienda uno solo (R-4.6-a).")


# ------------------------------------------------------------------ guardar / cargar
def guardar_resultado(resultado: ResultadoEntrenamiento, carpeta: str | Path, nombre: str = "base") -> Path:
    """Escribe <nombre>.config.json, .Q.npy, .historial.csv, .trazas.json e .instantaneas.npz."""
    carpeta = Path(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)
    (carpeta / f"{nombre}.config.json").write_text(
        json.dumps(_a_python(resultado.config), indent=2, ensure_ascii=False), encoding="utf-8"
    )
    np.save(carpeta / f"{nombre}.Q.npy", resultado.Q)
    resultado.historial.to_csv(carpeta / f"{nombre}.historial.csv", index=False)
    (carpeta / f"{nombre}.trazas.json").write_text(
        json.dumps(_a_python(resultado.trazas), ensure_ascii=False), encoding="utf-8"
    )
    np.savez_compressed(
        carpeta / f"{nombre}.instantaneas.npz",
        **{f"ep_{ep}": q for ep, q in resultado.instantaneas.items()},
    )
    return carpeta


def cargar_resultado(carpeta: str | Path, nombre: str = "base") -> ResultadoEntrenamiento:
    """Lee lo que escribió ``guardar_resultado``."""
    carpeta = Path(carpeta)
    config = json.loads((carpeta / f"{nombre}.config.json").read_text(encoding="utf-8"))
    Q = np.load(carpeta / f"{nombre}.Q.npy")
    historial = pd.read_csv(carpeta / f"{nombre}.historial.csv")
    trazas = json.loads((carpeta / f"{nombre}.trazas.json").read_text(encoding="utf-8"))
    with np.load(carpeta / f"{nombre}.instantaneas.npz") as datos:
        instantaneas = {int(k.removeprefix("ep_")): datos[k] for k in datos.files}
    instantaneas = dict(sorted(instantaneas.items()))
    return ResultadoEntrenamiento(Q=Q, historial=historial, trazas=trazas, instantaneas=instantaneas, config=config)
