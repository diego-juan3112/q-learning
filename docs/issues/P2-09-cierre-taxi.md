---
id: P2-09
titulo: "[P2-09] Cerrar Qlearning_Taxi.ipynb: autocontenido, conclusiones y verificación final"
milestone: "Integrante 2 · Taxi-v4"
asignados: [diego-juan3112]
labels: [integrante-2-taxi, "tipo:integracion"]
depende_de: []
rids: [R-7-b, R-7-d, R-7-e, R-5-c]
---

## 🎯 Objetivo
Dejar el notebook de Taxi **listo para entregar**: autocontenido, ejecutado de principio a fin, con portada, conclusiones y todos los R-ids de Taxi cubiertos. La §12 queda como marcador de posición para el Integrante 3.

## 📚 Qué vas a aprender
- Qué hace a un notebook reproducible por un tercero sin el repositorio.
- A sintetizar qué aprendió el agente, cómo, cómo lo representa y cómo decide.

## 📄 Requisitos que cubre
`R-7-b` entregable · `R-7-d` ejecutado y documentado · `R-7-e` explicar qué y cómo aprendió · `R-5-c` entrenamiento vs evaluación.

## 📂 Archivos
- `notebooks/Qlearning_Taxi.ipynb` → §0, §1 y §11, y revisión global.

## 🔌 Contratos
- [`contracts/31_notebook_taxi.md`](../../contracts/31_notebook_taxi.md) → "Criterios de notebook terminado"
- [`contracts/rubrica.json`](../../contracts/rubrica.json)

## 🪜 Pasos sugeridos
1. **§0 Portada:** título, los 3 integrantes, objetivo y tabla de contenido.
2. **§1 autocontenido:** reemplaza los imports de `../src` por `%load ../src/contratos.py` y `%load ../src/herramientas_rl.py` (ejecuta cada `%load` una vez para pegar el código).
3. **§11 Conclusiones:** qué aprendió, cómo lo aprendió (propagación del +20, castigo −10), cómo lo representa (Q 500 × 6) y cómo decide (argmax), con la frase sobre "entrenamiento modifica Q / evaluación consulta Q".
4. Recorre `rubrica.json` filtrando `aplica` ∋ `taxi` y comenta en esta issue dónde se cubre cada R-id.
5. **Restart & Run All**, guarda, y que no quede ningún `TODO` salvo la §12.

## ✅ Criterios de aceptación
- [ ] Portada completa con los 3 integrantes.
- [ ] Sin dependencia de `../src` (código pegado con `%load`).
- [ ] Conclusiones que responden a R-7-e e incluyen R-5-c.
- [ ] Restart & Run All sin errores, guardado con salidas.
- [ ] Comentario con la lista de R-ids de Taxi y su sección.

## 🧪 Cómo verificar
Copia solo el `.ipynb` a una carpeta fuera del repo y ejecútalo completo.

## 🔗 Dependencias
Ninguna para cerrar tu parte. La §12 la rellena {{P3-07}}.

## 🤖 Notas para la IA acompañante
Las conclusiones las redacta el estudiante a partir de sus resultados; ayuda a estructurarlas, no a rellenarlas con generalidades.
