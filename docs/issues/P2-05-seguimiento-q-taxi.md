---
id: P2-05
titulo: "[P2-05] Seguimiento de actualizaciones reales y análisis de la tabla Q en Taxi (§6 · 4.4)"
milestone: "Integrante 2 · Taxi-v4"
asignados: [diego-juan3112]
labels: [integrante-2-taxi, "tipo:analisis", "seccion:4.4"]
depende_de: []
rids: [R-4.4-a, R-4.4-b, R-4.4-c, R-4.4-d, R-4.4-e, R-4.4-f, R-5-b]
---

## 🎯 Objetivo
El **componente central** de la actividad: mostrar con tus datos cómo se calcularon al menos 3 actualizaciones de Q (una con −1, otra con −10 y otra con +20 terminal) y analizar, con instantáneas, cómo el valor de la entrega se **propaga** hacia atrás y explica el comportamiento del taxi.

## 📚 Qué vas a aprender
- A leer la aritmética de una actualización en tres situaciones muy distintas.
- Qué significa un **valor Q negativo** (pregunta 3 de la sección 6): costo esperado acumulado.
- Cómo se ve la **propagación**: el estado "pasajero a bordo, junto al destino" se vuelve positivo antes que los estados lejanos.

## 📄 Requisitos que cubre
`R-4.4-a` ≥3 actualizaciones con la tabla de 9 elementos · `R-4.4-b` instantáneas y estados representativos · `R-4.4-c` acción preferida · `R-4.4-d` influencia de −1, −10 y +20 · `R-4.4-e` propagación · `R-4.4-f` relación Q ↔ comportamiento · `R-5-b` (material para el video).

## 📂 Archivos
- `notebooks/Qlearning_Taxi.ipynb` → §6.

## 🔌 Contratos
- [`contracts/10_api_entrenamiento.md`](../../contracts/10_api_entrenamiento.md) (campos de la traza)
- [`contracts/20_api_herramientas.md`](../../contracts/20_api_herramientas.md) §1 (`tabla_actualizaciones`, `explicar_actualizacion`, `seleccionar_actualizaciones`, `evolucion_estado`)

## 🪜 Pasos sugeridos
1. Carga `resultados/taxi/base.*`.
2. Elige 3+ trazas:
   - un movimiento normal (r = −1);
   - una acción ilegal (r = −10);
   - una entrega (r = +20, `terminado=True`, sin futuro).
   Si alguna no aparece en los episodios trazados, añade ese episodio a `episodios_traza` y reentrena.
3. Tabla de 9 elementos y sustitución numérica completa de cada una (con `tabla_actualizaciones` y `explicar_actualizacion` si `herramientas-v1` ya existe; si no, a mano).
4. Elige 3 estados representativos y **decodifícalos**:
   - taxi sobre el pasajero sin recogerlo;
   - pasajero a bordo a un paso del destino;
   - pasajero a bordo lejos del destino.
5. Evolución de Q de las 6 acciones en las instantáneas y cambio de la acción preferida.
6. Propagación: compara cuándo se vuelve positivo el máximo Q de los estados cercanos y lejanos al destino.
7. Relación con el comportamiento: con la Q final, ¿la acción preferida en cada estado representativo es la que tomaría un buen conductor?

## ✅ Criterios de aceptación
- [ ] ≥3 actualizaciones reales (−1, −10 y +20 terminal) con su tabla y sustitución numérica.
- [ ] Una frase por actualización que explique **qué significa** el cambio.
- [ ] 3 estados representativos decodificados, con la evolución de Q y de la acción preferida.
- [ ] Análisis de la influencia de las penalizaciones y de la propagación, con evidencia de las instantáneas.
- [ ] Conexión explícita entre `argmax Q` y el comportamiento.

## 🧪 Cómo verificar
Recalcula a mano una sustitución: debe coincidir con `q_nuevo`.

## 🔗 Dependencias
Ninguna. Las funciones de P3 son opcionales aquí.

## 🤖 Notas para la IA acompañante
Esta parte se presenta en voz alta en el video (R-5-b). Toma las trazas de `res.trazas`; nunca las inventes. Usa `env.unwrapped.decode` para que cada estado tenga significado humano.
