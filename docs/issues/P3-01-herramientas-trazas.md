---
id: P3-01
titulo: "[P3-01] Herramientas de trazas: tabla de actualizaciones y sustitución numérica (4.4)"
milestone: "Integrante 3 · Herramientas, análisis y sustentación"
asignados: [aisc7]
labels: [integrante-3-herramientas, "tipo:implementacion", "seccion:4.4"]
depende_de: []
rids: [R-4.4-a, R-5-b]
---

## 🎯 Objetivo
Implementar en `src/herramientas_rl.py` las funciones que convierten un registro de traza en la **tabla de 9 elementos** de la sección 4.4 y en la **sustitución numérica** que se dirá en voz alta en el video.

## 📚 Qué vas a aprender
- Cada término de la regla de Q-learning y cómo presentarlo para que se entienda.
- El formateo de números en español (coma decimal) y la generación de Markdown desde Python.
- A escribir pruebas unitarias con un caso conocido (el ejemplo 2 → 2,28 del enunciado).

## 📄 Requisitos que cubre
`R-4.4-a` (la herramienta que usan P1 y P2) · `R-5-b` (la sustitución numérica del video).

## 📂 Archivos
- `src/herramientas_rl.py` → sección 1 (`explicar_actualizacion`, `tabla_actualizaciones`, `seleccionar_actualizaciones`).
- `tests/test_herramientas.py`

## 🔌 Contratos
- [`contracts/20_api_herramientas.md`](../../contracts/20_api_herramientas.md) §1 (firmas y formato exacto)
- [`contracts/schemas/registro_traza.schema.json`](../../contracts/schemas/registro_traza.schema.json)

## 🪜 Pasos sugeridos
1. `explicar_actualizacion`:
   - caso no terminal → 4 líneas (fórmula, sustitución, error, resultado y cambio);
   - caso terminal → indicar "sin término futuro (episodio terminado): objetivo = r".
2. `tabla_actualizaciones`: un DataFrame con índice = `FILAS_TABLA_44` y una columna por traza, con título `Ep. {episodio} · paso {paso}`.
3. `seleccionar_actualizaciones`: prioriza una terminal, una con r < −1 y una con `max_q_siguiente > 0`, sin repetir. Si no existen, completa con otras distintas.
4. Pruebas:
   - el ejemplo del enunciado (Q=2, r=1, maxQ=4, α=0,1, γ=0,95) produce un texto que contiene "2,28" y "+0,28";
   - un caso terminal;
   - la tabla tiene 9 filas;
   - la selección devuelve índices únicos y válidos con el fixture.

## ✅ Criterios de aceptación
- [ ] Las 3 funciones implementadas según el contrato (mismas firmas).
- [ ] La salida usa coma decimal y respeta el orden de filas de la sección 4.4.
- [ ] Pruebas para el ejemplo del enunciado, el caso terminal y el fixture, todas en verde.
- [ ] Ejemplo de uso con el fixture en tu laboratorio.

## 🧪 Cómo verificar
```bash
python -m pytest -q tests/test_herramientas.py
```

## 🔗 Dependencias
Ninguna (usa tu fixture de {{P3-00}}).

## 🤖 Notas para la IA acompañante
No cambies las firmas del contrato. Si necesitas un parámetro extra, que sea opcional y vaya al final. Cuida que el texto sea legible en voz alta: P1 y P2 lo leerán en el video.
