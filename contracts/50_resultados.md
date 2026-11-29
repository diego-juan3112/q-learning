# 50 · Archivos de resultados (`resultados/`)

**Escriben:** Integrante 1 (`resultados/cartpole/`) e Integrante 2 (`resultados/taxi/`).
**Leen:** Integrante 3 (preguntas de análisis, guion del video) y cualquiera que quiera comparar.

Guardar los resultados en archivos pequeños y con un formato fijo permite que el Integrante 3 escriba las conclusiones comparativas **sin volver a entrenar** y sin abrir el notebook de otro.

## Estructura

```
resultados/
  cartpole/
    base.config.json            # config usada (schema config_entrenamiento)
    base.Q.npy                  # tabla Q final
    base.historial.csv          # una fila por episodio (schema fila_historial)
    base.trazas.json            # lista de registros de traza (schema registro_traza)
    base.instantaneas.npz       # claves "ep_<n>" -> Q en ese episodio
    experimentos.resumen.csv    # salida de resumen_experimentos()
    evaluacion.metricas.json    # {"q_learning": {...}, "aleatorio": {...}} (schema metricas_evaluacion)
    hallazgos.md                # 5-10 viñetas con los hallazgos clave, escritas por el dueño del entorno
  taxi/
    (misma estructura)
```

`guardar_resultado(resultado, "resultados/taxi", "base")` y `cargar_resultado("resultados/taxi", "base")` (en `src/contratos.py`) escriben y leen los cinco primeros archivos. Para las variantes usa el nombre de la variante (`"alpha_0.05"`), pero **solo es obligatorio versionar `base`** y los resúmenes.

## Tamaño

- Los archivos deben ser pequeños (menos de ~5 MB en total por entorno). Q de CartPole con, por ejemplo, 6×6×12×12 bins × 2 acciones son unos 10 000 valores: es trivial.
- Las trazas: solo los episodios de `episodios_traza`. Si `base.trazas.json` supera ~2 MB, reduce los episodios trazados.
- **No** guardes GIF ni videos en `resultados/`: las animaciones viven dentro del notebook ejecutado.

## `hallazgos.md`

Escríbelo al cerrar la issue de evaluación (P1-08 / P2-08). El Integrante 3 lo usa para las preguntas 6 y el guion. Formato:

```markdown
# Hallazgos · <Entorno>
- Configuración final: alpha=…, gamma=…, episodios=…, (bins=… en CartPole)
- Evaluación (100 episodios, semillas 10000–10099): Q-learning media=… ± …, éxito=…%; aleatorio media=… ± …
- ¿Se alcanzó el criterio? sí/no — causa principal si no
- Experimento más revelador: …
- Actualización de Q más ilustrativa (episodio, paso): …
- Mayor dificultad encontrada: …
```
