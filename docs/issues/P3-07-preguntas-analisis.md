---
id: P3-07
titulo: "[P3-07] Responder las 8 preguntas de análisis con evidencia de ambos entornos (sección 6)"
milestone: "Integrante 3 · Herramientas, análisis y sustentación"
asignados: [aisc7]
labels: [integrante-3-herramientas, "tipo:analisis", "seccion:6", sincronizacion]
depende_de: [P1-08, P2-08]
rids: [R-6-1, R-6-2, R-6-3, R-6-4, R-6-5, R-6-6, R-6-7, R-6-8]
---

## 🎯 Objetivo
Responder las **8 preguntas de análisis** en `docs/analisis/preguntas.md`, cada una con un dato real de CartPole o de Taxi, y copiarlas a la §12 de **ambos** notebooks con un PR que toque solo esa celda.

## 📚 Qué vas a aprender
- A argumentar con evidencia: cada afirmación respaldada por una cifra o gráfica concreta.
- La visión de conjunto: en qué se parecen y en qué se diferencian FrozenLake, Taxi y CartPole para Q-learning tabular, y cuáles son sus límites.

## 📄 Requisitos que cubre
`R-6-1` … `R-6-8`.

## 📂 Archivos
- `docs/analisis/preguntas.md`
- Al final, **solo la celda Markdown de la §12** de `notebooks/Qlearning_CartPole.ipynb` y `notebooks/Qlearning_Taxi.ipynb`, con un aviso previo a los dueños.

## 🔌 Contratos
- [`contracts/40_preguntas_y_video.md`](../../contracts/40_preguntas_y_video.md): formato de cada respuesta.
- [`contracts/50_resultados.md`](../../contracts/50_resultados.md): `hallazgos.md` y archivos que puedes leer.

## 🪜 Pasos sugeridos
1. **Empieza ya**, sin esperar: redacta las preguntas conceptuales 2, 3, 4 y 8 usando tu Q-learning de referencia y el material de clase.
2. Cuando estén `resultados/cartpole/hallazgos.md` y `resultados/taxi/hallazgos.md` (después de {{P1-08}} y {{P2-08}}), completa las preguntas 1, 5, 6 y 7 con sus cifras. Puedes usar `cargar_resultado` para sacar evidencia adicional, como un valor Q negativo real de Taxi.
3. Pide a P1 y P2 que revisen las respuestas que hablan de su entorno (comentario en esta issue).
4. Cuando {{P1-09}} y {{P2-09}} estén fusionadas, abre un PR que **solo** reemplace la celda "TODO (P3-07)" de la §12 de cada notebook por el contenido de `preguntas.md`. No vuelvas a ejecutar el notebook: es Markdown.

## ✅ Criterios de aceptación
- [ ] 8 respuestas con el formato del contrato 40 (respuesta corta, desarrollo y evidencia).
- [ ] Cada una cita al menos un dato real (cifra o sección del notebook).
- [ ] Revisadas por P1 y P2 (comentario de aprobación en la issue).
- [ ] La §12 de ambos notebooks está rellena y no se modificó ninguna otra celda (revisa el diff del PR).

## 🧪 Cómo verificar
En el PR, el diff de cada `.ipynb` debe tocar solo la celda de la §12.

## 🔗 Dependencias
Para las preguntas 1, 5, 6 y 7: {{P1-08}} y {{P2-08}} (sus `hallazgos.md`). Para pegar en los notebooks: {{P1-09}} y {{P2-09}} fusionadas. Las preguntas conceptuales no dependen de nadie.

## 🤖 Notas para la IA acompañante
Nunca inventes cifras: si un dato aún no existe, deja `[pendiente: dato de hallazgos.md]`. Al editar los notebooks, cambia solo la celda §12 (busca la que contiene "TODO (P3-07)").
