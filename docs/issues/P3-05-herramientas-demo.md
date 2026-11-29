---
id: P3-05
titulo: "[P3-05] Herramienta de demostración con render y seguimiento de Q paso a paso (4.8)"
milestone: "Integrante 3 · Herramientas, análisis y sustentación"
asignados: [aisc7]
labels: [integrante-3-herramientas, "tipo:implementacion", "seccion:4.8"]
depende_de: []
rids: [R-4.8-a, R-4.8-b]
---

## 🎯 Objetivo
Implementar `demostrar_episodios` y `mostrar_gif`: episodios completos con la política greedy, renderizados con Gymnasium (`rgb_array`) y convertidos en GIF en memoria, junto con una tabla de seguimiento (estado, Q de cada acción, acción elegida, recompensa).

## 📚 Qué vas a aprender
- La API de render de Gymnasium y cómo construir animaciones con Pillow sin archivos externos (como en el notebook de clase de FrozenLake).
- Cómo hacer visible la **toma de decisiones** del agente: en cada paso gana la acción de mayor Q.

## 📄 Requisitos que cubre
`R-4.8-a` render de 3+ episodios con semillas fijas, sin descartar fallidos · `R-4.8-b` seguimiento de estado, Q, acción y recompensa.

## 📂 Archivos
- `src/herramientas_rl.py` → sección 5.
- `tests/test_herramientas.py`

## 🔌 Contratos
- [`contracts/20_api_herramientas.md`](../../contracts/20_api_herramientas.md) §5
- Referencia de clase: notebook "FrozenLake Original con render y animación", §9 (GIF con `PIL.Image.save(..., save_all=True)`).

## 🪜 Pasos sugeridos
1. Por cada semilla: `reset(seed)` y el primer fotograma; en bucle, Q de `s`, `a = argmax`, `step`, guardar la fila de seguimiento y el fotograma.
2. Limita los fotogramas con `max_fotogramas` (CartPole puede tener 500 pasos: está bien, pero cuida el tamaño); duración ~50 ms por fotograma en CartPole y ~400 ms en Taxi (parámetro opcional `ms_por_fotograma` al final).
3. `exito` con `es_exito` si se pasa.
4. `mostrar_gif` con `IPython.display.Image(data=gif_bytes, format="gif")`.
5. Pruebas: con Taxi y el fixture (2 semillas), `seguimiento` tiene las columnas del contrato y una fila por paso, `gif_bytes` empieza con `b"GIF8"` y no se descartan episodios.

## ✅ Criterios de aceptación
- [ ] Funciones de la sección 5 con las firmas del contrato.
- [ ] `seguimiento` con las columnas `paso, estado, Q_<accion>…, accion_elegida, recompensa, terminado, truncado`.
- [ ] GIF válido en memoria, sin escribir archivos.
- [ ] Funciona en CartPole y en Taxi (prueba manual en el laboratorio; captura en un comentario).
- [ ] Pruebas en verde.

## 🧪 Cómo verificar
```bash
python -m pytest -q tests/test_herramientas.py
```

## 🔗 Dependencias
Ninguna.

## 🤖 Notas para la IA acompañante
Cierra siempre el entorno (`env.close()`). No escribas GIF en disco. El nombre de las columnas `Q_<accion>` debe salir de `nombres_acciones` (quita los espacios o símbolos si molestan).
