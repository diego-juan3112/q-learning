---
id: P3-00
titulo: "[P3-00] Preparar mi entorno e implementar un Q-learning de referencia en Taxi para tener datos de prueba"
milestone: "Integrante 3 · Herramientas, análisis y sustentación"
asignados: [aisc7]
labels: [integrante-3-herramientas, "tipo:configuracion", "seccion:4.3"]
depende_de: []
rids: [R-4.3-a]
---

## 🎯 Objetivo
1. Dejar listo tu entorno local (venv, dependencias, hooks).
2. Implementar en tu laboratorio **tu propia** versión mínima de `entrenar_qlearning` (contrato 10) en Taxi, para generar un `ResultadoEntrenamiento` **real** con el que construir y probar las herramientas comunes **sin esperar** a P1 ni a P2.

## 📚 Qué vas a aprender
- Q-learning de primera mano (también lo sustentarás en el video).
- A trabajar **contra un contrato**: tus herramientas solo necesitan la *forma* de los datos, no el código de los demás.
- A crear *fixtures* de prueba pequeños y reproducibles.

## 📄 Requisitos que cubre
`R-4.3-a` (comprensión propia del algoritmo; los entregables los cubren P1 y P2).

## 📂 Archivos
- `notebooks/laboratorio/P3_referencia_taxi.ipynb`
- `tests/fixtures/taxi_mini.*`: un resultado pequeño guardado con `guardar_resultado` (por ejemplo, 300 episodios), para las pruebas.

## 🔌 Contratos
- [`contracts/10_api_entrenamiento.md`](../../contracts/10_api_entrenamiento.md)
- [`contracts/20_api_herramientas.md`](../../contracts/20_api_herramientas.md): tu contrato principal
- [`contracts/50_resultados.md`](../../contracts/50_resultados.md)

## 🪜 Pasos sugeridos
1. Puesta en marcha del README, incluida la verificación del paso 5 (gymnasium ≥ 1.3, ambos entornos y `core.hooksPath = .githooks`).
2. En tu laboratorio, implementa `entrenar_qlearning` siguiendo el pseudocódigo del contrato 10 (Taxi: `codificar_estado = int`, 500 estados).
3. Entrena ~2000 episodios y comprueba con `validar_trazas` / `validar_historial`.
4. Guarda un resultado **mini** (≈300 episodios, pocas trazas) con `guardar_resultado(res, "tests/fixtures", "taxi_mini")`. Debe pesar menos de 300 KB.
5. Crea `tests/test_herramientas.py` con una prueba que cargue el fixture (todavía sin probar ninguna herramienta).

## ✅ Criterios de aceptación
- [ ] Verificación del paso 5 del README OK (salida pegada en un comentario).
- [ ] `entrenar_qlearning` de referencia pasa `validar_trazas` y `validar_historial`.
- [ ] Fixture `tests/fixtures/taxi_mini.*` guardado (< 300 KB).
- [ ] `tests/test_herramientas.py` existe y `python -m pytest -q` pasa.

## 🧪 Cómo verificar
```bash
python -m pytest -q
```

## 🔗 Dependencias
Ninguna.

## 🤖 Notas para la IA acompañante
Esta implementación es de **referencia y para pruebas**: no reemplaza la de P1 ni la de P2. Explica cada línea: el estudiante deberá sustentar Q-learning en el video.
