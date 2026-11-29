---
id: P1-09
titulo: "[P1-09] Cerrar Qlearning_CartPole.ipynb: autocontenido, conclusiones y verificación final"
milestone: "Integrante 1 · CartPole-v1"
asignados: [SilvaG35083]
labels: [integrante-1-cartpole, "tipo:integracion"]
depende_de: []
rids: [R-7-a, R-7-d, R-7-e, R-5-c]
---

## 🎯 Objetivo
Dejar el notebook de CartPole **listo para entregar**: autocontenido, ejecutado de principio a fin, con portada, conclusiones y todos los R-ids de CartPole cubiertos. La §12 (preguntas) queda como marcador de posición para el Integrante 3.

## 📚 Qué vas a aprender
- Qué hace a un notebook reproducible por un tercero (el docente) sin acceso al repositorio.
- A sintetizar: qué aprendió el agente, cómo, cómo lo representa y cómo decide.

## 📄 Requisitos que cubre
`R-7-a` entregable · `R-7-d` ejecutado y documentado · `R-7-e` explicar qué y cómo aprendió · `R-5-c` entrenamiento vs evaluación (en las conclusiones).

## 📂 Archivos
- `notebooks/Qlearning_CartPole.ipynb` → §0, §1 y §11, y revisión global.

## 🔌 Contratos
- [`contracts/30_notebook_cartpole.md`](../../contracts/30_notebook_cartpole.md) → "Criterios de notebook terminado"
- [`contracts/rubrica.json`](../../contracts/rubrica.json)

## 🪜 Pasos sugeridos
1. **§0 Portada:** título, integrantes (los 3), objetivo y tabla de contenido con enlaces a las secciones.
2. **§1 autocontenido:** reemplaza `from contratos import *` / `from herramientas_rl import *` por dos celdas con `%load ../src/contratos.py` y `%load ../src/herramientas_rl.py`. Ejecuta cada `%load` una vez (el código se pega en la celda) y verifica que el notebook no importa nada de `../src`.
3. **§11 Conclusiones**, que respondan a:
   - ¿Qué aprendió el agente?
   - ¿Cómo lo aprendió? (actualizaciones TD y propagación)
   - ¿Cómo representa el conocimiento? (Q sobre estados discretizados)
   - ¿Cómo decide? (argmax)

   Incluye una frase explícita sobre "entrenamiento modifica Q / evaluación consulta Q".
4. Recorre `rubrica.json` filtrando `aplica` ∋ `cartpole` y marca en un comentario de esta issue dónde se cubre cada R-id.
5. **Kernel → Restart & Run All**, guarda y revisa que no quede ningún `TODO` excepto la §12.

## ✅ Criterios de aceptación
- [ ] Portada completa con los 3 integrantes.
- [ ] El notebook no depende de `../src`: código pegado con `%load`.
- [ ] Conclusiones que responden a las 4 preguntas de R-7-e e incluyen la distinción de R-5-c.
- [ ] Restart & Run All sin errores y guardado con salidas.
- [ ] Comentario en la issue con la lista de R-ids de CartPole y su sección.
- [ ] Sin `TODO` pendientes (salvo la §12).

## 🧪 Cómo verificar
Copia **solo** el `.ipynb` a una carpeta temporal fuera del repo, ábrelo y ejecútalo completo: debe funcionar.

## 🔗 Dependencias
Ninguna para cerrar tu parte. La §12 la rellena {{P3-07}} después, con un PR que solo toca esa celda.

## 🤖 Notas para la IA acompañante
Las conclusiones deben ser **del estudiante**: ayuda a estructurarlas a partir de sus resultados, no con frases genéricas. Comprueba que no quede ninguna celda con salidas de error.
