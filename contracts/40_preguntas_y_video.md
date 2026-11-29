# 40 · Preguntas de análisis (sección 6) y video (sección 5)

**Dueño:** Integrante 3 (`aisc7`). Los otros dos aportan sus `resultados/<entorno>/hallazgos.md` y su parte del video.

## Preguntas · `docs/analisis/preguntas.md`

Un solo archivo con las 8 preguntas, en este formato, que luego se copia a la §12 de **ambos** notebooks:

```markdown
### P1. ¿Qué diferencias existen entre la aplicación de Q-learning en FrozenLake, Taxi y CartPole?  <!-- R-6-1 -->
**Respuesta corta (1–2 líneas):** …
**Desarrollo:** … (conceptos + evidencia)
**Evidencia en nuestros resultados:** cifra o gráfica concreta, con referencia a la sección del notebook
(p. ej. "Taxi §9: 100 % de éxito; CartPole §9: media 312 ± 140").
```

Reglas:
- Cada respuesta cita **al menos un dato real** de `resultados/*/` o de los notebooks. Sin números inventados.
- Las preguntas conceptuales (2, 3, 4, 8) pueden redactarse desde el inicio. Las que dependen de resultados (1, 5, 6, 7) se completan cuando existan los `hallazgos.md`.
- Ejemplos sugeridos de evidencia: P3 (valor negativo) → una entrada negativa real de la Q de Taxi; P5 (propagación) → instantáneas de §6; P6 (más episodios) → un experimento de §8.

## Video · `docs/sustentacion/guion_video.md`

Duración total entre **12 y 18 min**. Participan **los tres**. Bloques obligatorios del enunciado:

| Bloque | Tiempo | Contenido | Quién presenta (sugerido) | Debe mostrar |
|---|---|---|---|---|
| 1 | 2 min | Caracterización de ambos entornos | P1 (CartPole) + P2 (Taxi) | §2 de cada notebook |
| 2 | 3 min | Implementación de Q-learning y discretización de CartPole | P1 | §3–§4 CartPole |
| 3 | 4 min | Seguimiento de actualizaciones reales de Q | P2 (Taxi) + P1 (CartPole) | §6, **con sustitución numérica dicha en voz alta** (R-5-b) |
| 4 | 3 min | Gráficas y experimentos | P3 | §7–§8 de ambos |
| 5 | 3 min | Demostración visual y decisiones del agente | P3 | §10, tabla de seguimiento |
| 6 | 2 min | Conclusiones y análisis comparativo | P3 (+ todos) | §11 y preguntas |

El guion lleva, por bloque, el texto aproximado, qué celda o gráfica se muestra en pantalla y una checklist. Checklist global obligatoria:

- [ ] Se sustituyen números en `Q(s,a) ← Q(s,a) + α [r + γ max Q(s′,a′) − Q(s,a)]` para al menos una actualización **por entorno** (R-5-b).
- [ ] Se dice explícitamente: *"durante el entrenamiento Q se modifica así…; durante la evaluación solo se consulta con argmax y no cambia"* (R-5-c), mostrando `q_sin_cambios = True`.
- [ ] Se usan resultados reales de los notebooks ejecutados.
- [ ] Hablan los tres integrantes.
- [ ] Duración final entre 12:00 y 18:00.
