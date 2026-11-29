# Contratos del proyecto

Un **contrato** es un acuerdo escrito sobre *qué forma* tienen las cosas que intercambiamos: nombres de funciones, columnas de tablas, archivos de resultados, secciones de los notebooks. Gracias a ellos los tres integrantes trabajan **en paralelo sin esperarse**:

- Integrante 1 (CartPole) e Integrante 2 (Taxi) producen datos **con la forma acordada**.
- Integrante 3 construye herramientas que **consumen esa forma**, sin necesitar el código de los otros.

> Regla de oro: **si necesitas cambiar un contrato, abre una issue o comenta en la tuya antes de cambiarlo.** Un cambio silencioso rompe el trabajo de otro integrante. Los cambios a `contracts/` requieren que los tres estén enterados (CODEOWNERS).

## Archivos

| Archivo | Qué define | Lo usan |
|---|---|---|
| [`00_convenciones.md`](00_convenciones.md) | Idioma, nombres, semillas, definición de éxito y diferencia entre terminado y truncado. | Todos |
| [`10_api_entrenamiento.md`](10_api_entrenamiento.md) | Firma de `entrenar_qlearning`, `ResultadoEntrenamiento` y el formato de trazas, historial e instantáneas. | P1 y P2 lo implementan; P3 lo consume |
| [`20_api_herramientas.md`](20_api_herramientas.md) | Firmas de las funciones comunes de `src/herramientas_rl.py` (gráficas, evaluación, experimentos, demo). | P3 lo implementa; P1 y P2 lo consumen |
| [`30_notebook_cartpole.md`](30_notebook_cartpole.md) | Estructura obligatoria de `Qlearning_CartPole.ipynb`. | P1 |
| [`31_notebook_taxi.md`](31_notebook_taxi.md) | Estructura obligatoria de `Qlearning_Taxi.ipynb`. | P2 |
| [`40_preguntas_y_video.md`](40_preguntas_y_video.md) | Formato de las respuestas de la sección 6 y del guion del video. | P3 (con aportes de todos) |
| [`50_resultados.md`](50_resultados.md) | Archivos que cada entorno guarda en `resultados/` para que otros los lean. | P1 y P2 escriben; P3 lee |
| [`rubrica.json`](rubrica.json) | Lista verificable de **todos** los requisitos (R-ids) con su issue y su criterio. | Todos y la IA, al cerrar issues |
| [`schemas/`](schemas/) | JSON Schema de configuración, traza, fila de historial, métricas y experimentos. | `src/contratos.py` los valida |

## ¿Por qué Markdown + JSON?

- **Markdown** explica el *porqué* y da ejemplos. Los modelos de IA y las personas lo leen bien.
- **JSON / JSON Schema** permite que el código **verifique** el contrato automáticamente (`src/contratos.py` en tu notebook y el check `contratos` del CI en cada PR). Si tu traza no cumple el schema, la validación falla antes de que otro integrante lo descubra.

## Validar tu trabajo contra el contrato

```python
import sys; sys.path.insert(0, "../src")
from contratos import validar_trazas, validar_historial, validar_config, validar_metricas

validar_config(config)            # lanza ErrorContrato con un mensaje claro si algo no cumple
validar_trazas(resultado.trazas)  # además comprueba la aritmética de cada actualización
validar_historial(resultado.historial)
```
