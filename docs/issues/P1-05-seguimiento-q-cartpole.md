---
id: P1-05
titulo: "[P1-05] Seguimiento de actualizaciones reales y análisis de la tabla Q en CartPole (§6 · 4.4)"
milestone: "Integrante 1 · CartPole-v1"
asignados: [SilvaG35083]
labels: [integrante-1-cartpole, "tipo:analisis", "seccion:4.4"]
depende_de: []
rids: [R-4.4-a, R-4.4-b, R-4.4-c, R-4.4-d, R-4.4-e, R-4.4-f, R-5-b]
---

## 🎯 Objetivo
El **componente central** de la actividad: mostrar con **tus propios datos** cómo se calcularon al menos 3 actualizaciones de Q (sustitución numérica completa) y analizar, con instantáneas, cómo evolucionan los valores de estados representativos y cómo eso explica el comportamiento del agente.

## 📚 Qué vas a aprender
- A leer una actualización: objetivo TD, error TD y corrección α·error.
- Qué significa que en CartPole la recompensa sea siempre +1: **el valor de Q mide cuánto tiempo más se espera sobrevivir**. Por eso el fallo (terminación → futuro 0) es lo que "enseña".
- Cómo se **propaga** el conocimiento: los estados cercanos a caer bajan primero, y después esa información llega a los estados anteriores.

## 📄 Requisitos que cubre
`R-4.4-a` ≥3 actualizaciones con la tabla de 9 elementos · `R-4.4-b` instantáneas y estados representativos · `R-4.4-c` evolución y acción preferida · `R-4.4-d` influencia de recompensas y penalizaciones · `R-4.4-e` propagación · `R-4.4-f` relación Q ↔ comportamiento · `R-5-b` (material para el video).

## 📂 Archivos
- `notebooks/Qlearning_CartPole.ipynb` → §6.

## 🔌 Contratos
- [`contracts/10_api_entrenamiento.md`](../../contracts/10_api_entrenamiento.md) (campos de la traza)
- [`contracts/20_api_herramientas.md`](../../contracts/20_api_herramientas.md) §1 (`tabla_actualizaciones`, `explicar_actualizacion`, `evolucion_estado`)
- Tabla de la sección 4.4 en [`docs/enunciado.md`](../../docs/enunciado.md)

## 🪜 Pasos sugeridos
1. Carga `resultados/cartpole/base.*` (o usa el resultado en memoria).
2. Elige **3 o más** trazas distintas entre sí:
   - una **terminal** (la barra cae: `objetivo = r`, sin futuro);
   - una del **inicio** del entrenamiento (Q casi en 0);
   - una **avanzada**, donde `max_q_siguiente` ya es grande (propagación).
3. Para cada una, arma la tabla de 9 elementos y escribe la sustitución numérica: `Q nuevo = q + α [r + γ·maxQ − q] = …`.
   - Si `herramientas-v1` ya está publicada, usa `tabla_actualizaciones` y `explicar_actualizacion`.
   - Si no, hazlo a mano con pandas: **no esperes** a nadie.
4. Elige 2–3 **estados representativos**: barra casi vertical y quieta, barra inclinada a la derecha cayendo y barra inclinada a la izquierda. Muestra la **tupla de bins** de cada uno y por qué es representativo.
5. Para cada estado, tabla de Q(s,←) y Q(s,→) en cada instantánea, con la acción preferida, y comenta cuándo cambia.
6. Explica la influencia de la terminación (único "castigo" en CartPole) y la propagación (¿qué estados "aprenden" primero?).
7. Relación Q ↔ comportamiento: si la barra cae a la derecha, ¿la Q prefiere empujar a la derecha? Compruébalo.

## ✅ Criterios de aceptación
- [ ] ≥3 actualizaciones reales con la tabla de 9 elementos y su sustitución numérica (al menos una terminal).
- [ ] Una frase por actualización que explique **qué significa** el cambio (sube o baja y por qué).
- [ ] 2–3 estados representativos justificados, con la evolución de Q a lo largo de las instantáneas.
- [ ] Comentario sobre el cambio de acción preferida, la influencia de la terminación y la propagación.
- [ ] Conexión explícita entre `argmax Q` y lo que el agente hace.
- [ ] Todo con números reales de tu entrenamiento.

## 🧪 Cómo verificar
Comprueba a mano (con calculadora) una de las sustituciones: debe coincidir con `q_nuevo` de la traza. `validar_trazas` ya garantiza la aritmética.

## 🔗 Dependencias
Ninguna. Las funciones de P3 son opcionales aquí: si aún no existen, construye las tablas tú mismo.

## 🤖 Notas para la IA acompañante
Este bloque se presenta en el video **en voz alta** (R-5-b): ayuda al estudiante a redactar la sustitución de forma que pueda leerla. No elijas trazas "bonitas" inventadas: tómalas de `res.trazas`. Si el estudiante no ve la propagación, sugiere comparar instantáneas tempranas y tardías de estados cercanos al fallo frente a estados lejanos.
