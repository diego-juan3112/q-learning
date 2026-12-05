# Preguntas de análisis

Issue #28 · P3-07 · Requisitos R-6-1…R-6-8.

**Estado:** borrador parcial. Las preguntas 2, 3, 4 y 8 tienen respuestas conceptuales con evidencia del repositorio; P1 y P2 todavía deben revisarlas. Las preguntas 1, 5, 6 y 7 esperan los hallazgos finales de #9 y #19. No copiar a §12 hasta que #10 y #20 estén integradas y los responsables hayan revisado el contenido.

Las cifras citadas describen los archivos actuales. Si los responsables cambian la discretización, el entrenamiento o los resultados, actualizar las respuestas antes de incorporarlas a los notebooks.

### P1. ¿Qué diferencias existen entre la aplicación de Q-learning en FrozenLake, Taxi y CartPole? <!-- R-6-1 -->

**Respuesta corta (1–2 líneas):** [pendiente: comparación revisada con los hallazgos de ambos entornos y el material de FrozenLake usado en clase].

**Desarrollo:** [pendiente: contrastar representación de estados, acciones, recompensas y dificultad observada en los experimentos. No atribuir parámetros ni resultados al notebook de clase mientras no esté disponible].

**Evidencia en nuestros resultados:** [pendiente: datos de `resultados/cartpole/hallazgos.md` y `resultados/taxi/hallazgos.md`, con referencias a §3 y §9 de ambos notebooks].

### P2. ¿Por qué es necesario discretizar CartPole? <!-- R-6-2 -->

**Respuesta corta (1–2 líneas):** CartPole entrega cuatro valores continuos. Para usarlos como índices de una tabla Q finita, agrupamos sus valores en intervalos y convertimos la combinación de bins en un entero.

**Desarrollo:** Discretizamos posición del carro, velocidad, ángulo y velocidad angular. La función recorta observaciones externas a los límites elegidos, obtiene un índice por variable y usa `np.ravel_multi_index` para localizar la fila de Q. Así podemos aprender con una tabla, aunque agrupemos observaciones distintas en el mismo estado. Si esas observaciones requieren acciones diferentes, el agente pierde precisión. Elegir más bins reduce ese agrupamiento, pero exige visitar más estados y almacenar más valores; los límites y divisiones deben justificarse con las observaciones y los resultados.

**Evidencia en nuestros resultados:** [CartPole §3](../../notebooks/Qlearning_CartPole.ipynb) y [configuración actual](../../configs/cartpole_base.json) usan `(3, 3, 6, 6)`: 324 estados y Q de 324 × 2, con 648 valores. La función usa las cuatro variables y recorta los extremos; la sección muestra dos conversiones de observaciones reales a índices enteros. Estos valores corresponden a la representación actual, no acreditan el desempeño final.

### P3. ¿Qué representa un valor negativo en la tabla Q? <!-- R-6-3 -->

**Respuesta corta (1–2 líneas):** Un Q negativo estima un retorno descontado negativo para esa pareja estado-acción según lo aprendido. La política compara las acciones de la misma fila; puede preferir un valor negativo si las otras opciones son peores.

**Desarrollo:** En Taxi, los pasos cuestan −1 y las recogidas o entregas ilegales cuestan −10. Una acción puede acumular ese coste inmediato y una estimación negativa del futuro. Q no es la recompensa de un solo paso ni una probabilidad de fracaso: incorpora experiencias anteriores y el descuento gamma. Para elegir, `argmax` busca el mayor valor disponible, aunque toda la fila sea negativa. Un valor negativo tampoco demuestra que Q haya convergido; depende de qué transiciones y acciones haya explorado el agente.

**Evidencia en nuestros resultados:** En la [Q base guardada de Taxi](../../resultados/taxi/base.Q.npy), `Q[189, 4] = −15,53190945549171` después de 5000 episodios. El estado 189 se decodifica como taxi en `(1, 4)`, pasajero en Y y destino G; la acción 4 intenta recoger al pasajero fuera de su ubicación. El valor aprendido es más negativo que la penalización inmediata de −10 porque incorpora la estimación del retorno futuro. [Taxi §6](../../notebooks/Qlearning_Taxi.ipynb) analiza las penalizaciones y compara acciones del mismo estado.

### P4. ¿Por qué durante el entrenamiento no siempre se selecciona la acción de mayor Q? <!-- R-6-4 -->

**Respuesta corta (1–2 líneas):** Al principio Q contiene estimaciones sin experiencia suficiente. La exploración permite probar acciones que podrían producir mejores retornos y corregir esas estimaciones.

**Desarrollo:** Con epsilon-greedy, el agente explora con probabilidad epsilon y explota los máximos de Q en el resto de los pasos. Si usara solo `argmax` desde una tabla de ceros, los empates o las primeras experiencias podrían dirigirlo a una parte reducida del entorno. La reducción de epsilon aumenta la explotación conforme acumula experiencias, conservando el mínimo definido en la configuración. Durante la evaluación del agente aprendido se consulta la política greedy sin exploración y sin modificar Q: allí medimos el comportamiento que la tabla ya permite decidir.

**Evidencia en nuestros resultados:** Las [trazas base de Taxi](../../resultados/taxi/base.trazas.json) conservan 200 pasos del episodio 1: los 200 tienen `epsilon=1,0` y `exploro=True`. La [configuración base](../../configs/taxi_base.json) define epsilon inicial 1, mínimo 0,05 y decaimiento 0,999. [Taxi §4](../../notebooks/Qlearning_Taxi.ipynb) implementa la elección con un generador reproducible. Esto documenta la exploración del entrenamiento; no sustituye la evaluación final de §9.

### P5. ¿Cómo se evidencia la propagación de recompensas en la tabla Q? <!-- R-6-5 -->

**Respuesta corta (1–2 líneas):** [pendiente: respuesta comparativa respaldada por los hallazgos finales de ambos responsables].

**Desarrollo:** [pendiente: seleccionar transiciones y estados representativos de §6, comparar instantáneas cercanas y lejanas a una entrega o a un fallo y explicar el término gamma × máximo Q siguiente].

**Evidencia en nuestros resultados:** [pendiente: dato de cada `hallazgos.md`, con episodio, paso, estado e instantáneas verificables. Taxi §6 ya contiene un análisis que P2 debe confirmar para la respuesta conjunta].

### P6. ¿Por qué aumentar los episodios no garantiza mejores resultados? <!-- R-6-6 -->

**Respuesta corta (1–2 líneas):** [pendiente: vincular la explicación con los experimentos finales de §8].

**Desarrollo:** [pendiente: contrastar cobertura de estados, discretización, exploración y tasas de aprendizaje con las curvas reales. Distinguir rendimiento con exploración de evaluación greedy y evitar afirmar una mejora o un deterioro que las corridas no demuestren].

**Evidencia en nuestros resultados:** [pendiente: configuración, presupuesto, métrica y comparación verificable de §8 y los hallazgos de ambos entornos].

### P7. ¿Cuál entorno presentó mayores dificultades y por qué? <!-- R-6-7 -->

**Respuesta corta (1–2 líneas):** [pendiente: conclusión del equipo tras disponer de los resultados finales de ambos entornos].

**Desarrollo:** [pendiente: comparar dificultades observadas, ajustes necesarios, estabilidad y evaluación. No decidir solo por la cantidad de estados de Q ni presentar la dificultad teórica como si fuera una observación experimental].

**Evidencia en nuestros resultados:** [pendiente: métricas finales y experimentos de `resultados/cartpole/hallazgos.md` y `resultados/taxi/hallazgos.md`].

### P8. ¿Qué limitaciones tiene Q-learning tabular al aumentar el espacio de estados? <!-- R-6-8 -->

**Respuesta corta (1–2 líneas):** Cada estado adicional requiere valores para sus acciones y experiencias para aprenderlos. Una tabla grande aumenta memoria y tiempo de exploración; las filas no comparten lo aprendido por semejanza entre observaciones.

**Desarrollo:** Q almacena un valor por pareja estado-acción. Con el mismo presupuesto de entrenamiento, añadir estados deja menos oportunidades para visitar cada pareja. En CartPole, aumentar la resolución de las cuatro variables multiplica sus combinaciones; reducirla ahorra memoria, pero agrupa situaciones que podrían necesitar decisiones distintas. Las actualizaciones propagan valor mediante transiciones observadas y el máximo Q siguiente: no interpolan entre estados parecidos ni garantizan aprender acciones en regiones que el agente no visita.

**Evidencia en nuestros resultados:** [CartPole §3](../../notebooks/Qlearning_CartPole.ipynb) compara `(1, 1, 6, 12)`, `(3, 3, 6, 6)` y `(6, 6, 12, 12)`: 72, 324 y 5184 estados. Con dos acciones y `float64`, requieren 1152, 5184 y 82944 bytes para Q. Duplicar los bins de la configuración actual en las cuatro variables multiplica por 16 los estados y la memoria. La comparación cuantifica el coste de representación; no demuestra que la alternativa más grande aprenda mejor.
