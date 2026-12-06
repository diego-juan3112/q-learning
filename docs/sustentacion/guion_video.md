# Guion del video de sustentación

Issue #29 · P3-08 · R-5-a, R-5-b, R-5-c y R-5-d.

**Integrantes:** Santiago (CartPole), Diego (Taxi) y Ana (herramientas, comparación y sustentación).

**Duración prevista: 17 minutos.** Los seis bloques conservan los tiempos sugeridos en la sección 5 de `docs/enunciado.md`, transcripción disponible del documento de requisitos. El PDF original no está disponible en el repositorio: no se pudo cotejar su contenido directamente. Los datos siguientes corresponden a `main`, revisión `ff5c8a5`. La duración real requiere ensayo.

Este texto sirve para practicar: cada integrante debe comprenderlo y adaptarlo a su manera de hablar. Las pausas para señalar código, recorrer tablas y reproducir animaciones forman parte del tiempo asignado. No se trata de leer el texto seguido para llenar los minutos.

## Orden de grabación

| Bloque | Tiempo | Responsable | Qué abrir |
|---|---|---|---|
| 1. Caracterización | 00:00–02:00 · 2 min | Santiago y Diego | §2 de ambos notebooks |
| 2. Implementación y discretización | 02:00–05:00 · 3 min | Santiago | CartPole §3–§5; Taxi §4–§5 |
| 3. Actualizaciones reales de Q | 05:00–09:00 · 4 min | Diego y Santiago | §6 de ambos notebooks |
| 4. Gráficas y experimentos | 09:00–12:00 · 3 min | Ana | §7–§8 de ambos notebooks |
| 5. Evaluación y demostración | 12:00–15:00 · 3 min | Ana, Santiago y Diego | §9–§10 de ambos notebooks |
| 6. Conclusiones y comparación | 15:00–17:00 · 2 min | Los tres | §11 de ambos notebooks |

Los archivos que se comparten en pantalla son `notebooks/Qlearning_CartPole.ipynb` y `notebooks/Qlearning_Taxi.ipynb`. Las referencias § indican sus encabezados numerados; no números de celda que puedan cambiar.

## 1. Caracterización · 00:00–02:00

### 00:00–01:00 · Santiago

**En pantalla:** portada de CartPole, luego §2 con el entorno renderizado y una transición real. Señalar las cuatro componentes de la observación y las dos acciones.

**Qué decir:**

> «Somos Santiago, Diego y Ana. Implementamos Q-learning tabular en CartPole-v1 y Taxi-v4 para estudiar cómo aprende un agente y cómo usa lo aprendido para decidir. Yo presentaré CartPole; Diego, Taxi; y Ana, las herramientas y la comparación de resultados».
>
> «En CartPole el agente empuja un carro a la izquierda o a la derecha para mantener una barra en equilibrio. Observa posición y velocidad del carro, ángulo y velocidad angular de la barra. Recibe un punto por paso: más pasos significan más tiempo de equilibrio. El episodio termina si supera el límite de posición o inclinación; se trunca si llega a 500 pasos. Aquí mostramos una acción real y el cambio que produjo en la observación».

**Acción:** señalar la acción, observación siguiente y recompensa de la transición de §2, sin atribuir a una sola acción el resultado de todo el episodio.

### 01:00–02:00 · Diego

**En pantalla:** Taxi §2, mapa, espacios y transición de exploración.

**Qué decir:**

> «En Taxi-v4 el objetivo es recoger al pasajero y llevarlo a su destino con pocos movimientos y sin acciones ilegales. Hay seis acciones: sur, norte, este, oeste, recoger y dejar. Un movimiento normal cuesta un punto; recoger o dejar de forma ilegal cuesta diez; entregar correctamente da veinte y termina el episodio. El límite de tiempo es de 200 pasos».
>
> «El estado combina cinco filas, cinco columnas, cinco ubicaciones del pasajero —incluido dentro del taxi— y cuatro destinos: 5 × 5 × 5 × 4 = 500 estados. Por eso la tabla tiene 500 filas y seis columnas. En este mapa podemos ver dónde están el taxi, el pasajero y el destino, y aquí la consecuencia de una acción real».

**Acción:** ubicar los tres elementos en el mapa y señalar la recompensa de la acción mostrada.

## 2. Implementación y discretización · 02:00–05:00

### 02:00–03:10 · Santiago: de observación continua a tabla

**En pantalla:** CartPole §3, límites, bins, conversión y `Q.shape`.

**Qué decir:**

> «CartPole devuelve números continuos. Una tabla necesita un conjunto finito de filas, así que dividimos las cuatro variables en intervalos: 3 para posición, 3 para velocidad, 6 para ángulo y 6 para velocidad angular. Obtenemos 324 estados y una Q de 324 × 2: 648 valores, que en float64 ocupan 5184 bytes».
>
> «Para posición usamos −2,4 a 2,4 y para ángulo aproximadamente −0,2095 a 0,2095 radianes, relacionados con los límites de terminación. Para las velocidades usamos percentiles 1 y 99 de 500 recorridos aleatorios: aproximadamente −1,381 a 1,343 y −1,978 a 2,047. Recortamos observaciones fuera de esos intervalos para mantener índices válidos. Esto agrupa situaciones distintas y pierde detalle, pero permite una tabla pequeña».
>
> «Aquí seguimos el ejemplo real de la celda: convertimos las cuatro observaciones a sus bins y luego usamos `np.ravel_multi_index` para obtener un entero entre 0 y 323. Ese entero selecciona la fila de Q. Taxi ya entrega un entero y no necesita esta discretización».

**Acción:** recorrer el ejemplo ejecutado de §3, señalando observación → tupla de bins → índice → fila de Q. No intentar deducir el índice solo mirando valores redondeados.

### 03:10–04:10 · Santiago: cómo aprende

**En pantalla:** función de entrenamiento de §4 y parámetros de §5; luego la configuración de Taxi.

**Qué decir:**

> «Inicializamos Q en cero. Epsilon-greedy explora con probabilidad epsilon y, en los demás casos, escoge la acción con mayor Q. Explorar permite descubrir acciones que todavía no parecen buenas. Después de actuar, calculamos el objetivo temporal, restamos el valor anterior y corregimos una fracción de ese error con alpha».
>
> «En CartPole entrenamos 20 000 episodios, con alpha inicial 0,1, mínimo 0,05 y decaimiento 0,9999. Gamma es 0,995, para valorar la supervivencia futura. Epsilon empieza en 1, disminuye por un factor de 0,9997 y tiene mínimo 0,01. En Taxi entrenamos 5000 episodios, con alpha 0,1, gamma 0,95 y epsilon de 1 a 0,05 con factor 0,999. Son parámetros que contrastamos con experimentos, no garantías de convergencia».

### 04:10–05:00 · Santiago: terminal frente a truncado

**En pantalla:** líneas que calculan `futuro`, `objetivo`, `error_td`, actualizan Q y cortan el episodio.

**Qué decir:**

> «El episodio se corta cuando `terminado` o `truncado` es verdadero. Pero solo `terminado` elimina el futuro de la actualización: si el problema terminó, el objetivo es la recompensa inmediata. Si se alcanzó el límite de tiempo, conservamos el máximo Q siguiente porque el estado no es terminal. La regla es Q nuevo igual a Q anterior más alpha por objetivo menos Q anterior. Ahora mostraremos la sustitución con datos guardados de nuestros entrenamientos».

## 3. Actualizaciones reales de Q · 05:00–09:00

Mostrar las tablas y fórmulas de §6 con zoom. Los valores son capturados **antes** de actualizar. El valor registrado como `q_nuevo` pertenece a esa transición; no tiene por qué coincidir con la tabla final después de miles de actualizaciones posteriores. Ambos notebooks conservan al menos tres trazas analizadas; el video desarrolla las siguientes.

### 05:00–07:00 · Diego: entrega y propagación en Taxi

**En pantalla:** Taxi §6, traza del episodio 500, paso 28. Estado 479, acción 5 (Dejar), siguiente estado 475; recompensa 20; `terminado=True`, `truncado=False`. El estado 479 sitúa al taxi en fila 4, columna 3, con pasajero a bordo y destino B.

**Qué decir mientras señala cada dato:**

> «Esta es una entrega real. Antes de actualizar, Q valía 19,806045254042495. Alpha es 0,1 y gamma 0,95. Como la entrega termina el episodio, no usamos valor futuro. El objetivo es 20».
>
> «El error es 20 menos 19,806045254042495: aproximadamente 0,193954745957505. Q nuevo es 19,806045254042495 más 0,1 por ese error: 19,825440728638245. Coincide con el registro. Una actualización acerca el valor al premio de entrega; no lo reemplaza de golpe porque alpha es 0,1».

**Fórmula que debe verse y explicarse, con redondeo solo para exposición:**

```text
objetivo = 20                       (terminal: sin futuro)
error_td = 20 − 19,806045254042495 ≈ 0,193954745957505
Q nuevo = 19,806045254042495 + 0,1 × (20 − 19,806045254042495)
        = 19,825440728638245
```

**Luego, en pantalla:** otra traza de §6, episodio 500, paso 17: estado 87, Recoger, siguiente 99; recompensa −1; no terminal ni truncada.

> «Aquí el premio aún no llegó, pero el estado siguiente ya tiene un valor positivo. El objetivo incorpora ese conocimiento y mejora el valor de recoger».

```text
objetivo = −1 + 0,95 × 1,0968584015827023 ≈ 0,042015481503567
error_td = 0,042015481503567 − (−1,611777089693139)
         ≈ 1,653792571196706
Q nuevo = −1,611777089693139 + 0,1 × 1,653792571196706
        ≈ −1,4463978325734683
```

> «El valor sigue siendo negativo, pero mejoró. Q estima retorno descontado, no solo la recompensa del paso. En las instantáneas y la ruta de §10 vemos la cadena cercana a la entrega: 20, 18 y 16,1. Cada estado anterior incorpora −1 más 0,95 por el siguiente. Así se propaga el premio hacia decisiones anteriores».

**Acción:** señalar las instantáneas independientes y esa cadena. No afirmar que las instantáneas muestran cada actualización intermedia.

### 07:00–09:00 · Santiago: actualización avanzada y caída en CartPole

**En pantalla:** CartPole §6, tabla del episodio 20 000, paso 129: estado 159, acción 1 (Derecha), siguiente estado 158; recompensa 1; no terminal ni truncada.

**Qué decir:**

> «Esta transición viene de una observación continua convertida al estado 159. Antes de actuar, Q de derecha era 197,90246603858282. El máximo del estado siguiente era 197,904372164293. En esta etapa alpha ya llegó a 0,05 y gamma es 0,995».
>
> «Sustituimos: el objetivo es 1 más 0,995 por 197,904372164293, que da 197,91485030347152. Restamos el valor anterior: el error es 0,01238426488870914. Corregimos el cinco por ciento de ese error y obtenemos 197,90308525182726. Es el valor registrado».

```text
objetivo = 1 + 0,995 × 197,904372164293 = 197,91485030347152
error_td = 197,91485030347152 − 197,90246603858282
         = 0,01238426488870914
Q nuevo = 197,90246603858282 + 0,05 × 0,01238426488870914
        = 197,90308525182726
```

**Luego, en pantalla:** traza terminal del episodio 1, paso 56: estado 142, Derecha, siguiente 178; recompensa 1; `terminado=True`, `truncado=False`.

> «La caída no tiene una penalización negativa en la recompensa estándar: este paso también entrega un punto. Lo que cambia es que no hay futuro. El objetivo es 1 y la actualización queda así».

```text
objetivo = 1
error_td = 1 − 0,198955 = 0,801045
Q nuevo = 0,198955 + 0,1 × 0,801045 = 0,2790595
```

> «Aquí Q aumenta porque todavía era menor que 1. No debemos decir que toda caída reduce Q. En el estado representativo 164, las instantáneas muestran que la acción preferida cambia durante el entrenamiento. Al final, izquierda vale aproximadamente 196,535 y derecha 197,826. Son estimaciones de retorno descontado, no puntos ganados en una sola acción».

## 4. Gráficas y experimentos · 09:00–12:00

### 09:00–10:00 · Ana: interpretar las tres gráficas

**En pantalla:** §7 de ambos notebooks; preparar las tres gráficas de cada entorno en pestañas para evitar desplazamientos largos.

**Qué decir:**

> «Las herramientas comunes nos permiten representar recompensa con media móvil, valores Q por acción y pasos por episodio. En CartPole, la media móvil de 100 episodios pasa de 23,12 en el episodio 100 a 498,12 en el 10 000. Cruza 475 en el episodio 6438. La recompensa y los pasos coinciden porque cada paso suma uno».
>
> «La gráfica de Q del estado 164 muestra cambios de preferencia entre izquierda y derecha. En Taxi, la media móvil de recompensa se vuelve positiva en el episodio 2067 y la tasa móvil de éxito alcanza el 95 % en el 755. Para interpretar eficiencia miramos los pasos de episodios exitosos: pocos pasos en un episodio fallido no significan una buena entrega».

**Acción:** señalar ejes y ventana de 100; distinguir una recompensa puntual de su media móvil. Mostrar también la evolución de Q de Taxi, sin limitarse a las curvas de recompensa.

### 10:00–11:00 · Ana: experimentos de CartPole

**En pantalla:** CartPole §8, tabla base/`gamma_0.90`/`epsilon_rapido` y curvas comparativas.

> «Comparamos tres configuraciones con 5000 episodios cada una, la misma semilla y tablas independientes. Respecto a la base, cambiamos un parámetro por variante. En los últimos 100 episodios de entrenamiento, la base obtuvo 208,93; gamma 0,90 obtuvo 342,89; y el decaimiento de epsilon más rápido obtuvo 500».
>
> «La base alcanzó el umbral diagnóstico de 195 en el episodio 4572; epsilon rápido, en el 1476. Las desviaciones finales fueron 127,15, 147,94 y cero. Gamma menor mejoró la media frente a la base con ese presupuesto, pero tuvo mayor dispersión. Conservamos este resultado aunque contradijo parte de la hipótesis. Estos datos son de entrenamiento con 5000 episodios: no sustituyen la evaluación de la tabla final entrenada durante 20 000».

### 11:00–12:00 · Ana: experimentos de Taxi

**En pantalla:** Taxi §8, cuatro configuraciones y comparación greedy de esa sección.

> «En Taxi comparamos la base y tres variantes: gamma 0,6, decaimiento de epsilon 0,995 y alpha 0,05. Las curvas de entrenamiento podían parecer similares al final; al consultar las políticas sin exploración apareció una diferencia importante: gamma 0,6 obtuvo solo 68 % de éxito y recompensa media −57,70 en la estimación de §8».
>
> «Con menor descuento, el premio distante influye menos y algunas decisiones quedan casi empatadas. Acelerar el decaimiento de epsilon adelantó la media positiva del episodio 2067 al 1164, con la misma calidad final observada. Alpha 0,05 aprendió más despacio. Esto no demuestra que esos valores sean mejores en cualquier semilla: nuestras conclusiones se limitan a las corridas realizadas».

**Acción:** señalar la configuración desfavorable. No mezclar las semillas de estimación de §8 con las de evaluación formal de §9.

## 5. Evaluación y demostración · 12:00–15:00

### 12:00–13:00 · Ana: comparación formal

**En pantalla:** §9 de ambos notebooks: tabla Q-learning frente a aleatorio, rango de semillas y `q_sin_cambios=True`.

> «Durante el entrenamiento Q se modifica así; durante la evaluación solo se consulta con argmax y no cambia».

**Acción al decirlo:** señalar brevemente la actualización de §4 y volver al `q_sin_cambios=True` de §9. Mostrar ambas evidencias, no solo pronunciar la frase.

> «Evaluamos 100 episodios por agente y entorno. Dentro de cada entorno usamos las mismas semillas para ambas políticas, distintas de las de entrenamiento. CartPole usa 31000–31099 para evitar el rango ya entrenado; Taxi usa 10000–10099. El agente aprendido no explora ni actualiza Q».

| Resultado de §9 | CartPole Q | CartPole aleatorio | Taxi Q | Taxi aleatorio |
|---|---:|---:|---:|---:|
| Recompensa media ± desviación | 500 ± 0 | 22,61 ± 11,94 | 8,05 ± 2,51 | −768,10 ± 77,23 |
| Éxito | 100 % | 0 % | 100 % | 4 % |
| Pasos medios | 500 | 22,61 | 12,95 | 197,89 |

> «CartPole supera la referencia de 475. Taxi supera el 95 % de éxito y tiene media positiva. Taxi aprendido no cometió acciones ilegales; el aleatorio tuvo 3179 recogidas y 3166 entregas penalizadas. Entre sus episodios exitosos, los pasos medios fueron 12,95 para Q y 147,25 para el aleatorio. Son resultados de estas 100 condiciones iniciales, no una garantía universal».

### 13:00–14:00 · Santiago: decisiones de CartPole

**En pantalla:** CartPole §10, tabla de tres episodios, animación y seguimiento del episodio 2026.

> «Conservamos las semillas 2026, 2027 y 2028 fijadas antes de ejecutar: los tres episodios llegaron a 500 pasos. Aquí vemos la barra y las decisiones reales. En el primer paso, estado 158, izquierda vale 197,8366 y derecha 197,5793: elegimos izquierda y recibimos un punto. En el segundo, estado 159, derecha vale 197,9016 y supera a izquierda, que vale 197,4615: elegimos derecha».
>
> «La acción coincidió con argmax en los 500 pasos y Q permaneció sin cambios. Los GIF muestrean fotogramas del recorrido completo. El límite de 500 pasos indica éxito para esta actividad, no equilibrio indefinido».

**Acción:** mostrar las tres animaciones de §10 y detenerse en la tabla para explicar dos decisiones; no esperar 500 pasos en tiempo real para cada una.

### 14:00–15:00 · Diego: decisiones de Taxi

**En pantalla:** Taxi §10, tres animaciones y seguimiento de la semilla 2028.

> «Usamos las mismas tres semillas de demostración: 2026, 2027 y 2028. Taxi terminó en 7, 9 y 16 pasos, con recompensas 14, 12 y 5. No descartamos episodios; los tres tuvieron éxito».
>
> «En el primer paso de la semilla 2028, estado 191, la mejor acción es oeste con Q aproximado −2,16; las otras cinco valen menos. Ejecutarla da −1. Un valor negativo puede ser la mejor opción si todavía faltan muchos pasos para cobrar la entrega. Al final, en el estado 479, Dejar tiene Q cercano a 20; lo elegimos, recibimos +20 y termina el episodio».
>
> «Aquí están los seis valores de cada fila, la acción y la recompensa. La comprobación final confirma que Q sigue igual a la guardada. Además, la verificación con búsqueda en anchura encontró cero pasos extra en las 100 evaluaciones; esa búsqueda comprueba las rutas, no intervino en el entrenamiento».

**Acción:** señalar los seis Q del estado 191 y el estado 479 al final. Mostrar la igualdad de Q tras la demostración.

## 6. Conclusiones y comparación · 15:00–17:00

### 15:00–15:45 · Santiago

**En pantalla:** CartPole §11 y la tabla de discretización de §3.

> «La mayor dificultad de CartPole fue representar cuatro variables continuas con una tabla manejable. Agruparlas en 324 estados permitió aprender una política que logró 500 puntos en las 100 evaluaciones, pero distintas observaciones pueden compartir una fila y requerir acciones diferentes. Más divisiones aumentan la memoria y las visitas necesarias para aprender».
>
> «Los experimentos muestran que aumentar episodios por sí solo no garantiza mejorar: también importan exploración, descuento y representación. Con 5000 episodios, el decaimiento rápido de epsilon superó a la base en nuestras corridas».

### 15:45–16:30 · Diego

**En pantalla:** Taxi §11 y cadena de propagación de §6.

> «En Taxi ya teníamos estados discretos. El reto fue aprender recorridos eficientes y distinguir recogidas y entregas correctas. El premio final se propaga hacia acciones anteriores mediante gamma y el máximo Q siguiente. Las penalizaciones reducen el atractivo de las acciones ilegales».
>
> «Un valor Q negativo estima un retorno descontado negativo, no necesariamente una acción inválida. Tampoco conviene elegir siempre el máximo mientras entrenamos: sin exploración podríamos repetir decisiones pobres. El experimento con gamma 0,6 mostró que una curva de entrenamiento aceptable puede ocultar una política greedy deficiente».

### 16:30–17:00 · Ana

**En pantalla:** conclusiones de ambos notebooks; mencionar la comparación con FrozenLake sin atribuir resultados no disponibles del notebook de clase.

> «FrozenLake y Taxi permiten tablas con estados discretos; CartPole exige discretizar observaciones continuas para nuestra solución tabular. En los tres aprendemos valores mediante interacción, recompensa y actualizaciones de Q. La tabla representa el conocimiento, y argmax lo convierte en una decisión».
>
> «Ambos agentes superaron las referencias en las evaluaciones realizadas. Al crecer el espacio de estados, la tabla requiere más memoria y experiencia. Nuestra evidencia está en las trazas, instantáneas, experimentos y evaluación separada: permite explicar qué aprendieron, cómo lo aprendieron y cómo lo usan».

## Preparación, grabación y edición

1. **Revisar el contenido.** Santiago y Diego comprueban sus datos y aprueban sus intervenciones en #29. Ana verifica las comparaciones. Los tres adaptan el texto a sus palabras y practican las fórmulas; no basta con leer comentarios del código.
2. **Preparar pantalla.** Abrir los dos notebooks con sus salidas guardadas. Usar zoom que permita leer estados, fórmulas y métricas. Preparar pestañas por sección y cerrar notificaciones. No reentrenar durante la grabación.
3. **Comprobar ejecución antes de grabar.** Los responsables ejecutan sus notebooks desde kernel limpio, guardan y comprueban que las cifras coincidan con este guion. Si cambian los resultados, actualizan las frases correspondientes; no deben conservar cifras antiguas para favorecer la presentación.
4. **Ensayar 17 minutos.** Incluir desplazamientos, cambios de presentador y animaciones. Si excede 18 minutos, recortar repeticiones; conservar las dos sustituciones numéricas, entrenamiento frente a evaluación y los seis bloques. Si queda por debajo de 12, desarrollar las decisiones y evidencias, sin rellenar con lectura de código.
5. **Grabar.** Usar OBS Studio o la herramienta que el equipo tenga disponible. Pueden grabar una sesión con pantalla compartida y cambios de voz, o grabar los intervalos asignados y unirlos. Hacer primero una prueba corta de audio y legibilidad. La sección 5 disponible exige participación y pantalla; no confirma una obligación de cámara encendida.
6. **Editar.** Ana une los fragmentos en el orden de la tabla y añade rótulos con nombre y bloque. Mantener legibles las fórmulas y las tablas. Para mostrar los tres recorridos de cada entorno dentro del bloque, usar las animaciones completas ya muestreadas del notebook; si se acelera la reproducción, indicarlo. No ocultar fallos ni presentar una muestra como si fuera toda la evaluación.
7. **Revisar y entregar.** Ver el montaje completo, verificar duración de 12 a 18 minutos, audio de los tres y lectura de datos. Registrar enlace y minutos de evidencia en #30; comprobar permisos de acceso. No guardar el video ni GIF externos pesados en el repositorio. La plataforma concreta de entrega debe confirmarse con el docente.

## Evidencia y pendientes reales

Los números del guion proceden de §6–§10 de ambos notebooks, `resultados/cartpole/` y `resultados/taxi/` en `ff5c8a5`. La revisión del guion no sustituye una nueva ejecución integral de los notebooks.

- [x] Seis bloques con tiempos contiguos que suman 17 minutos; reparto entre Santiago, Diego y Ana (R-5-a, R-5-d).
- [x] Sustituciones numéricas reales por entorno, con terminal y no terminal, contrastadas con `base.trazas.json` (R-5-b).
- [x] Frase explícita de entrenamiento frente a evaluación y ubicación de `q_sin_cambios=True` (R-5-c).
- [x] Instrucciones de pantalla, gráficas, experimentos, evaluación y tres demostraciones por entorno.
- [ ] Aprobación de las intervenciones por Santiago y Diego en #29.
- [ ] Ensayo cronometrado: registrar fecha, duración y ajustes en #29.
- [ ] Completar y revisar las ocho respuestas de #28: **§12 de ambos notebooks aún contiene TODO en la revisión consultada**. No afirmar que todos los entregables están completos.
- [ ] Revisar la excepción de semillas: CartPole usa 31000–31099 y evita el solapamiento, pero `contracts/00_convenciones.md` aún indica 10000–10099 para la evaluación común. El guion refleja la ejecución real; no modifica ese contrato.
- [ ] Grabación, edición, revisión conjunta y enlace accesible en #30. El guion no acredita que el video ya exista.
