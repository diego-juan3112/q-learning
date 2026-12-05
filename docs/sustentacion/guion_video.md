# Guion del video de sustentación

Issue #29 · P3-08 · Requisitos R-5-a, R-5-b, R-5-c y R-5-d.

**Estado:** propuesta de 17 minutos, pendiente de ensayo, resultados finales y aprobación de P1/P2 en #29. Los espacios entre corchetes requieren datos de los notebooks finales; no deben leerse como resultados obtenidos.

## Reparto y tiempos propuestos

| Bloque | Intervalo | Duración | Responsable | Pantalla |
|---|---|---|---|---|
| 1. Caracterización de los entornos | 00:00–02:00 | 2 min | P1 y P2 | §2 de ambos notebooks |
| 2. Algoritmo y discretización | 02:00–05:00 | 3 min | P1 | CartPole §3–§4; actualización de Taxi §4 |
| 3. Actualizaciones reales de Q | 05:00–09:00 | 4 min | P2 y P1 | §6 de ambos notebooks |
| 4. Gráficas y experimentos | 09:00–12:00 | 3 min | P3 | §7–§8 de ambos notebooks |
| 5. Demostración y evaluación | 12:00–15:00 | 3 min | P3 | §9–§10 de ambos notebooks |
| 6. Conclusiones y análisis | 15:00–17:00 | 2 min | P3, con cierre de P1/P2 | §11–§12 de ambos notebooks |

P1: `SilvaG35083`, responsable de CartPole. P2: `diego-juan3112`, responsable de Taxi. P3: `aisc7`, responsable de herramientas y sustentación. Cada integrante debe aprobar su parte y explicar el código con sus palabras.

## 1. Caracterización · 00:00–02:00

**P1, primer minuto:**

- Mostrar un render de CartPole-v1 y las cuatro observaciones: posición, velocidad, ángulo y velocidad angular.
- Explicar las dos acciones y el objetivo de mantener el equilibrio. Cada paso entrega +1; la recompensa acumulada coincide con los pasos.
- Señalar la terminación por posición o ángulo y el truncamiento a los 500 pasos.

**P2, segundo minuto:**

- Mostrar el mapa de Taxi-v4, la posición del taxi, pasajero y destino.
- Mostrar los 500 estados y seis acciones. Explicar −1 por paso, −10 por recogida o entrega ilegal y +20 por entrega correcta.
- Distinguir la entrega terminal del truncamiento a los 200 pasos.

**Evidencia en pantalla:** una acción real por entorno y su observación/recompensa, tomadas de §2. No sustituir Taxi-v4 por otra versión.

## 2. Algoritmo y discretización · 02:00–05:00

**P1:**

- En CartPole §3, recorrer una observación real hasta sus cuatro bins y su índice entero con `np.ravel_multi_index`.
- Mostrar los límites y bins finales, su justificación, el recorte de observaciones externas y `Q.shape`. Completar antes de grabar: `[bins finales]`, `[n_estados × 2]` y `[memoria de Q]`.
- Comparar esa representación con la Q de Taxi, de 500 × 6, que recibe el estado discreto del entorno.
- En §4, señalar la elección epsilon-greedy: exploración para conocer acciones y explotación para usar lo aprendido. Mostrar alpha, gamma, episodios y reducción de epsilon, con las justificaciones de §5.
- Recorrer `q_anterior`, `futuro`, `objetivo`, `error_td` y `q_nuevo` en el código. El episodio acaba con `terminado or truncado`; solo `terminado` anula el futuro.

**Evidencia en pantalla:** función de discretización, fila de hiperparámetros y actualización que ejecutaron los integrantes. Reservar los cálculos numéricos para el siguiente bloque.

## 3. Actualizaciones reales · 05:00–09:00

Dedicar dos minutos a Taxi y dos a CartPole. Cada responsable elige una traza real de §6, identifica episodio y paso, muestra los valores anteriores a la actualización y sustituye los números en voz alta. Conservar en el notebook al menos tres actualizaciones por entorno, aunque el video detalle una de cada uno.

### Taxi · P2 · 05:00–07:00

**Traza por confirmar con P2:** episodio `[episodio]`, paso `[paso]`, estado `[s y decodificación]`, acción `[a]`, siguiente estado `[s']`, `terminado=[valor]`, `truncado=[valor]`.

Sustitución que P2 debe completar con la traza elegida:

```text
futuro = [0 si terminó; máximo Q siguiente en otro caso]
objetivo = [recompensa] + [gamma] × [futuro] = [objetivo calculado]
error_td = [objetivo] − [q_anterior] = [error calculado]
Q nuevo = [q_anterior] + [alpha] × [error_td] = [q_nuevo almacenado]
```

- Explicar el efecto de la recompensa de esa transición: coste, penalización o entrega.
- Si la traza termina, decir que no hay término futuro. Mostrar en otra fila de §6 cómo se propaga el +20 antes de la entrega.
- Comprobar que el cálculo coincide con el registro de Q actualizado, usando la precisión original y mostrando el redondeo solo para exponer.

### CartPole · P1 · 07:00–09:00

**Traza por confirmar con P1:** episodio `[episodio]`, paso `[paso]`, observación `[cuatro valores]`, estado discretizado `[s]`, acción `[a]`, siguiente estado `[s']`, `terminado=[valor]`, `truncado=[valor]`.

Sustitución que P1 debe completar con la traza elegida:

```text
futuro = [0 si terminó; máximo Q siguiente en otro caso]
objetivo = [recompensa] + [gamma] × [futuro] = [objetivo calculado]
error_td = [objetivo] − [q_anterior] = [error calculado]
Q nuevo = [q_anterior] + [alpha] × [error_td] = [q_nuevo almacenado]
```

- Conectar la observación continua con el índice de Q que se actualiza.
- Mostrar el caso terminal de §6: la recompensa estándar sigue siendo +1, pero la caída anula el futuro. Si se muestra un truncamiento, conservar el máximo Q siguiente.
- Señalar una instantánea independiente de Q y compararla con otra posterior. No presentar la tabla final como si fuera el valor justo después de una transición anterior.

## 4. Gráficas y experimentos · 09:00–12:00

**P3:**

- Dedicar un minuto a §7: recompensa con media móvil, evolución de Q por acción y pasos por episodio. En CartPole relacionar recompensa y duración; en Taxi separar pasos de episodios exitosos y fallidos.
- Dedicar dos minutos a §8: mostrar la base y las dos variantes de cada entorno, indicando qué parámetro cambió y qué se mantuvo.
- Citar un dato real de velocidad, estabilidad y resultado final por entorno: `[CartPole: configuración, episodio umbral, media y desviación]`; `[Taxi: configuración, episodio umbral, media y desviación]`.
- Incluir un resultado desfavorable y explicar qué permite concluir. Si una configuración no alcanza el umbral, mostrar ese hecho.
- Distinguir estas métricas de entrenamiento con exploración de las métricas greedy del siguiente bloque. Una semilla y pocas corridas no prueban una ventaja general de un hiperparámetro.

**Evidencia en pantalla:** gráficas y tablas finales de P1/P2. No usar el fixture de 300 episodios ni la prueba de CartPole con Q de ceros como resultados finales.

## 5. Demostración y evaluación · 12:00–15:00

**P3:**

- En el primer minuto, mostrar §9: al menos 100 episodios por agente y entorno, las mismas semillas para greedy y aleatorio, separadas del entrenamiento. Mostrar recompensa media y desviación, éxito y pasos; en Taxi, también penalizaciones y pasos exitosos.
- Decir: **«Durante el entrenamiento Q se modifica así; durante la evaluación solo se consulta con argmax y no cambia»**. Al decir «así», señalar la actualización de §4; al decir «no cambia», mostrar `q_sin_cambios = True` en la tabla de §9 de cada notebook.
- Dar el veredicto con datos: `[CartPole: media y éxito]`; `[Taxi: media y éxito]`. Comparar con media ≥ 475 en CartPole y éxito ≥ 95 % con media positiva en Taxi. Si falla un criterio, explicar las causas respaldadas por §8.
- En los dos minutos restantes, abrir §10 y mostrar una animación por entorno junto a su seguimiento: estado, Q de todas las acciones, argmax y recompensa. Señalar dónde termina o se trunca.
- Mostrar que cada notebook contiene tres episodios completos, con semillas fijadas antes de ejecutar, incluidos los fallidos. Usar las animaciones ya ejecutadas para respetar el tiempo del video.

**Evidencia por completar:** `[semillas de demostración de CartPole y Taxi]` y `[comprobación de integridad de Q durante las demostraciones]`.

## 6. Conclusiones · 15:00–17:00

**P3, primer minuto:**

- En §11 y §12, conectar qué aprendió cada agente, cómo lo aprendió, cómo lo representa y cómo decide, con un dato de cada entorno.
- Comparar FrozenLake, Taxi y CartPole con las respuestas revisadas de #28. Si no está disponible el notebook de clase, no atribuirle configuraciones ni resultados que no se hayan comprobado.
- Explicar una limitación de discretizar y otra del crecimiento de la tabla Q. Vincular la dificultad principal de cada entorno con sus experimentos.

**P1 y P2, treinta segundos cada uno:**

- Cada responsable explica la mayor dificultad de su entorno y una conclusión que respalde con un resultado propio: `[conclusión de P1]`, `[conclusión de P2]`.
- Si no alcanza el desempeño de referencia, reconocerlo y señalar la evidencia del análisis.

## Plan de grabación propuesto

**Pendiente técnico de P1:** con la configuración actual de [CartPole](../../configs/cartpole_base.json), 20000 episodios y semilla base 42 producirían las semillas 43–20042. Ese rango incluye las semillas de evaluación 10000–10099. P1 debe resolver el solapamiento en su entrenamiento/evaluación (#5 y #9), respetando el contrato de semillas, antes de afirmar que usa condiciones iniciales nuevas.

1. P1 y P2 revisan los bloques asignados y registran su aprobación en #29. Los tres completan los espacios pendientes con las versiones finales de los notebooks.
2. P3 coordina un ensayo con cronómetro. Registrar duración `[pendiente]`, fecha `[pendiente]` y ajustes `[pendiente]`; la tabla propone 17 minutos, pero no acredita una duración real.
3. Usar OBS Studio si el equipo dispone de él; acordar otra herramienta de grabación si hace falta. Cada integrante graba su voz y pantalla para sus bloques; P3 reúne y une los fragmentos en el orden de la tabla.
4. Antes de grabar, ejecutar los notebooks desde kernel limpio y guardar sus salidas. Preparar las pestañas en §2, §3–§4, §6, §7–§8, §9–§10 y §11–§12; ampliar las fórmulas para que se lean.
5. Revisar sonido y legibilidad con una toma corta. Grabar sin reentrenar durante el video; usar las salidas y animaciones conservadas. Mantener los resultados desfavorables en pantalla cuando se analicen.
6. P3 revisa el montaje con los otros dos: duración entre 12:00 y 18:00, participación de los tres, cálculos numéricos de ambos entornos y distinción entrenamiento/evaluación.
7. Los integrantes publican y entregan el video según indique el docente. Registrar el enlace y los minutos de evidencia en #30. No guardar el video en el repositorio.

## Checklist de revisión y entrega

- [ ] P1 y P2 aprobaron su parte en #29 y confirmaron el reparto propuesto.
- [ ] #10 y #20 aportan los notebooks finales ejecutados; #28 aporta las respuestas revisadas.
- [ ] No quedan espacios entre corchetes sin completar con datos verificados.
- [ ] El equipo comprobó que las semillas de evaluación no se usaron para entrenar.
- [ ] El ensayo duró entre 12 y 18 minutos; duración real: `[pendiente]`.
- [ ] El video final dura entre 12 y 18 minutos y se escucha a los tres (R-5-a).
- [ ] Taxi: sustitución numérica de una actualización real; minuto `[pendiente]` (R-5-b).
- [ ] CartPole: sustitución numérica de una actualización real; minuto `[pendiente]` (R-5-b).
- [ ] Frase entrenamiento/evaluación y `q_sin_cambios=True` visibles; minuto `[pendiente]` (R-5-c).
- [ ] El video recorre los seis bloques (R-5-d), con resultados de los notebooks finales.
- [ ] El equipo revisó el video completo y registró el enlace en #30.
