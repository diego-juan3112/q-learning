# Enunciado · Actividad final de Sistemas Inteligentes I

> Transcripción en Markdown del documento oficial *"Actividad Final - Sistemas Inteligentes I"* (Ingeniería de Sistemas y Computación).
> Cada requisito tiene un identificador **R-id** (por ejemplo `R-4.4-a`). Los R-ids se usan en `contracts/rubrica.json`, en las issues y en los notebooks para saber qué cubre cada cosa.
> Si este archivo y el PDF original difieren, **manda el PDF**.

---

## 1. Contextualización

En el aprendizaje por refuerzo, un agente adquiere conocimiento interactuando con su entorno. Experimenta las consecuencias de sus acciones y modifica progresivamente su comportamiento para maximizar las recompensas futuras. En clase se estudió Q-learning con **FrozenLake**. En esta actividad ese conocimiento se extiende a dos problemas con características diferentes, analizando tanto la capacidad de resolverlos como el proceso mediante el cual el agente aprende.

## 2. Objetivo

Implementar, entrenar y evaluar agentes con **Q-learning tabular** en dos entornos de simulación, analizando la evolución del aprendizaje, la tabla Q, la influencia de los hiperparámetros y la calidad de las políticas aprendidas.

## 3. Entornos de trabajo

| Reto | Entorno | Descripción | Dificultad principal | Documentación |
|---|---|---|---|---|
| 1 | `CartPole-v1` | Mantener una barra en equilibrio desplazando un carro a la izquierda o a la derecha. | El espacio de estados es **continuo**. | https://gymnasium.farama.org/environments/classic_control/cart_pole/ |
| 2 | `Taxi-v4` | Recoger un pasajero y llevarlo a su destino, minimizando movimientos innecesarios y penalizaciones. | 500 estados discretos y 6 acciones. | https://gymnasium.farama.org/environments/toy_text/taxi/ |

> `Taxi-v4` existe desde **Gymnasium 1.3.0**. Por eso `requirements.txt` exige `gymnasium>=1.3`.

## 4. Desarrollo de la actividad

### 4.1. Exploración y comprensión del entorno

Para **cada entorno**, tomando como referencia el notebook de clase:

| R-id | Requisito |
|---|---|
| `R-4.1-a` | Identificar el objetivo del agente, la representación de los estados y las acciones disponibles. |
| `R-4.1-b` | Identificar el sistema de recompensas y penalizaciones. |
| `R-4.1-c` | Identificar las condiciones de **terminación** y de **truncamiento** de un episodio. |
| `R-4.1-d` | Identificar las dimensiones y la estructura de la tabla Q. |
| `R-4.1-e` | Visualizar el entorno y ejecutar algunas acciones, explicando sus consecuencias. |

### 4.2. Representación del espacio de estados

| R-id | Entorno | Requisito |
|---|---|---|
| `R-4.2-taxi` | Taxi | Analizar la codificación de los estados a partir de la posición del taxi, la ubicación del pasajero y su destino. |
| `R-4.2-cp-a` | CartPole | Diseñar e implementar una discretización de las **cuatro variables**: posición del carro (ubicación horizontal), velocidad del carro (rapidez y dirección del desplazamiento), ángulo de la barra (inclinación respecto a la vertical) y velocidad angular (rapidez y dirección de la inclinación). |
| `R-4.2-cp-b` | CartPole | Justificar los intervalos, los límites y la cantidad de divisiones. |
| `R-4.2-cp-c` | CartPole | Explicar su efecto en el tamaño de la tabla Q. |
| `R-4.2-cp-d` | CartPole | Mostrar cómo una observación continua se convierte en un estado discreto. |

### 4.3. Implementación y entrenamiento

| R-id | Requisito |
|---|---|
| `R-4.3-a` | Implementar Q-learning tabular con una estrategia **epsilon-greedy** de exploración y explotación, usando la actualización `Q(s,a) ← Q(s,a) + α [r + γ maxₐ′ Q(s′,a′) − Q(s,a)]`. |
| `R-4.3-b` | Definir y **justificar** α (tasa de aprendizaje), γ (factor de descuento) y el número de episodios. |
| `R-4.3-c` | Implementar el ciclo de entrenamiento y las actualizaciones de Q. |

### 4.4. Seguimiento y análisis de la tabla Q (componente central)

| R-id | Requisito |
|---|---|
| `R-4.4-a` | Seleccionar **al menos tres actualizaciones reales** de la tabla Q por entorno y explicar en detalle cómo se calcularon, registrando la tabla de abajo. |
| `R-4.4-b` | Almacenar **instantáneas** de la tabla Q en distintos momentos del entrenamiento y elegir estados representativos. |
| `R-4.4-c` | Analizar la evolución de los valores de las acciones y los cambios en la acción preferida. |
| `R-4.4-d` | Analizar la influencia de las recompensas y penalizaciones. |
| `R-4.4-e` | Analizar la propagación del conocimiento entre estados. |
| `R-4.4-f` | Analizar la relación entre la tabla Q y el comportamiento aprendido. |

Tabla que se debe registrar por cada actualización (`R-4.4-a`):

| Elemento | Valor registrado |
|---|---|
| Episodio y paso | Identificación de la transición |
| Estado actual y acción | s, a |
| Estado siguiente | s′ |
| Recompensa | r |
| Valor Q anterior | Q(s,a) |
| Máximo Q futuro | max Q(s′,a′), si corresponde |
| Objetivo temporal | r + γ max Q(s′,a′), o r si el episodio termina |
| Error temporal | Objetivo menos valor Q anterior |
| Valor Q actualizado | Q nuevo (s,a) |

**Ejemplo ilustrativo:** si Q(s,a) = 2, r = 1, max Q(s′,a′) = 4, α = 0,1 y γ = 0,95, en una transición no terminal:
`Q nuevo = 2 + 0,1 [1 + 0,95 × 4 − 2] = 2,28`, es decir, el valor de la acción aumenta en 0,28. **Hay que hacer este procedimiento con los datos propios del entrenamiento.**

### 4.5. Visualización y análisis del desempeño

Como mínimo, para **cada entorno**:

| R-id | Gráfica | Análisis requerido |
|---|---|---|
| `R-4.5-a` | Recompensa acumulada por episodio | Incluir la media móvil y explicar la tendencia y las fluctuaciones. |
| `R-4.5-b` | Evolución de los valores Q de un estado | Comparar las acciones y explicar cómo cambia su preferencia. |
| `R-4.5-c` | Pasos por episodio | Explicar por qué en CartPole es deseable que aumenten los pasos y por qué en Taxi, que se reduzcan en los episodios exitosos, puede indicar eficiencia. |
| `R-4.5-d` | (todas) | Títulos, ejes, unidades cuando corresponda e **interpretación de los resultados reales**. No basta con presentar las gráficas. En CartPole con la recompensa estándar, la recompensa acumulada y los pasos coinciden. |

### 4.6. Experimentación con hiperparámetros

| R-id | Requisito |
|---|---|
| `R-4.6-a` | Al menos **tres configuraciones** por entorno: una base y dos variantes, cambiando preferiblemente **un solo hiperparámetro** por experimento. |
| `R-4.6-b` | Comparar curvas de aprendizaje, velocidad, estabilidad y resultados finales. |

### 4.7. Evaluación del agente entrenado

| R-id | Requisito |
|---|---|
| `R-4.7-a` | Comparar la política aprendida con un **agente aleatorio** con al menos **100 episodios** de evaluación por agente y entorno, con **semillas distintas** a las de entrenamiento y las **mismas condiciones iniciales** para ambas políticas. |
| `R-4.7-b` | Durante la evaluación **no actualizar Q** ni aplicar exploración al agente entrenado. |
| `R-4.7-c` | Indicadores para ambos entornos: recompensa promedio y desviación estándar; tasa de éxito y pasos promedio. |
| `R-4.7-d` | Indicadores solo para Taxi: recogidas y entregas penalizadas; pasos promedio en los episodios exitosos. |
| `R-4.7-e` | Criterios de desempeño de referencia: **CartPole-v1**, recompensa promedio ≥ 475 en 100 episodios (un episodio exitoso alcanza 500 pasos); **Taxi-v4**, tasa de éxito ≥ 95 % y recompensa promedio positiva (un episodio exitoso entrega correctamente al pasajero). Si no se alcanzan, analizar las posibles causas y respaldar las conclusiones con los experimentos. |

### 4.8. Demostración del comportamiento aprendido

| R-id | Requisito |
|---|---|
| `R-4.8-a` | Visualizar ambos agentes con la renderización de Gymnasium. Mostrar **al menos tres episodios completos** por entorno, con semillas fijadas de antemano y **sin descartar episodios fallidos**. |
| `R-4.8-b` | En al menos uno de ellos, seguir el estado actual, los valores Q de las acciones disponibles, la acción seleccionada y la recompensa obtenida. |

## 5. Video de sustentación

| R-id | Requisito |
|---|---|
| `R-5-a` | Video de **12 a 18 minutos** que explique y demuestre el desarrollo. Compartir pantalla, mostrar los notebooks y usar resultados reales. **Todos los integrantes deben participar.** |
| `R-5-b` | Es **obligatorio** hacer la sustitución numérica en la expresión de Q-learning para mostrar cómo se calculan los nuevos valores de la tabla Q. No basta con mostrar código, leer comentarios o presentar solo el funcionamiento final. |
| `R-5-c` | Distinguir explícitamente dos momentos: durante el **entrenamiento**, cómo se modifica Q; durante la **evaluación**, cómo se consulta Q para decidir sin modificarla. |
| `R-5-d` | Seguir los bloques de tiempo sugeridos (ver la tabla de abajo). |

| Tiempo sugerido | Contenido |
|---|---|
| 2 min | Caracterización de ambos entornos. |
| 3 min | Implementación de Q-learning y discretización de CartPole. |
| 4 min | Seguimiento detallado de actualizaciones reales de Q. |
| 3 min | Gráficas y experimentos. |
| 3 min | Demostración visual y decisiones de los agentes. |
| 2 min | Conclusiones y análisis comparativo. |

## 6. Preguntas de análisis

| R-id | Pregunta |
|---|---|
| `R-6-1` | ¿Qué diferencias existen entre la aplicación de Q-learning en FrozenLake, Taxi y CartPole? |
| `R-6-2` | ¿Por qué es necesario discretizar CartPole? |
| `R-6-3` | ¿Qué representa un valor negativo en la tabla Q? |
| `R-6-4` | ¿Por qué durante el entrenamiento no siempre se selecciona la acción de mayor Q? |
| `R-6-5` | ¿Cómo se evidencia la propagación de recompensas en la tabla Q? |
| `R-6-6` | ¿Por qué aumentar los episodios no garantiza mejores resultados? |
| `R-6-7` | ¿Cuál entorno presentó mayores dificultades y por qué? |
| `R-6-8` | ¿Qué limitaciones tiene Q-learning tabular al aumentar el espacio de estados? |

## 7. Entregables

| R-id | Requisito |
|---|---|
| `R-7-a` | `Qlearning_CartPole.ipynb`: implementación, entrenamiento, experimentación, visualizaciones y análisis. |
| `R-7-b` | `Qlearning_Taxi.ipynb`: implementación, entrenamiento, experimentación, visualizaciones y análisis. |
| `R-7-c` | Video de sustentación: explicación técnica y demostración de los agentes. |
| `R-7-d` | Los notebooks deben estar **completamente ejecutados** y documentados, con las gráficas, tablas y resultados. No se requiere informe adicional: el análisis va en celdas Markdown. |
| `R-7-e` | El propósito no es solo resolver los entornos, sino explicar **qué aprendió el agente, cómo lo aprendió, cómo representa ese conocimiento y cómo lo usa para decidir**. |
| `R-7-f` | Grupos de máximo 3 personas; todas participan en el video. |
